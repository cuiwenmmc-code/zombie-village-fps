using System;
using System.Drawing;
using System.IO;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Windows.Forms;
using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.WinForms;

namespace Huangcun
{
    internal static class Boot
    {
        [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
        private static extern bool SetDllDirectory(string lpPathName);

        internal static string Root;

        [STAThread]
        private static void Main()
        {
            Root = Path.Combine(
                Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                "HuangcunShichao");
            string bin = Path.Combine(Root, "bin");
            string game = Path.Combine(Root, "game");
            string data = Path.Combine(Root, "profile");
            Directory.CreateDirectory(bin);
            Directory.CreateDirectory(game);
            Directory.CreateDirectory(data);

            Extract("Microsoft.Web.WebView2.Core.dll", Path.Combine(bin, "Microsoft.Web.WebView2.Core.dll"));
            Extract("Microsoft.Web.WebView2.WinForms.dll", Path.Combine(bin, "Microsoft.Web.WebView2.WinForms.dll"));
            Extract("WebView2Loader.dll", Path.Combine(bin, "WebView2Loader.dll"));
            SetDllDirectory(bin);

            AppDomain.CurrentDomain.AssemblyResolve += OnResolve;

            Extract("index.html", Path.Combine(game, "index.html"));

            Log("Main: extraction done, runtime=" + Environment.Version);
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.ThreadException += delegate(object s, System.Threading.ThreadExceptionEventArgs e)
            {
                Log("ThreadException: " + e.Exception);
            };
            AppDomain.CurrentDomain.UnhandledException += delegate(object s, UnhandledExceptionEventArgs e)
            {
                Log("UnhandledException: " + e.ExceptionObject);
            };
            try
            {
                Log("Main: creating form");
                Application.Run(new GameForm(game, data));
            }
            catch (Exception ex)
            {
                Log("Main: unhandled " + ex);
                throw;
            }
        }

        private static Assembly OnResolve(object sender, ResolveEventArgs args)
        {
            string simple = new AssemblyName(args.Name).Name;
            string path = Path.Combine(Root, "bin", simple + ".dll");
            if (File.Exists(path)) return Assembly.LoadFrom(path);
            return null;
        }

        internal static void Log(string message)
        {
            try
            {
                File.AppendAllText(
                    Path.Combine(Root, "boot.log"),
                    DateTime.Now.ToString("HH:mm:ss") + "  " + message + Environment.NewLine);
            }
            catch { }
        }

        // 资源内嵌在 exe 里，每次启动按长度比对后落盘，保证跑的是最新版
        internal static void Extract(string resourceName, string dest)
        {
            Assembly asm = Assembly.GetExecutingAssembly();
            using (Stream input = asm.GetManifestResourceStream(resourceName))
            {
                if (input == null) throw new InvalidOperationException("缺少内嵌资源: " + resourceName);
                FileInfo fi = new FileInfo(dest);
                if (fi.Exists && fi.Length == input.Length) return;
                string tmp = dest + ".tmp";
                using (FileStream output = new FileStream(tmp, FileMode.Create, FileAccess.Write))
                {
                    byte[] buffer = new byte[81920];
                    int n;
                    while ((n = input.Read(buffer, 0, buffer.Length)) > 0)
                        output.Write(buffer, 0, n);
                }
                if (File.Exists(dest)) File.Delete(dest);
                File.Move(tmp, dest);
            }
        }
    }

    internal sealed class GameForm : Form
    {
        private readonly string gameDir;
        private readonly string dataDir;
        private WebView2 web;
        private bool fullscreen;

        internal GameForm(string gameDir, string dataDir)
        {
            this.gameDir = gameDir;
            this.dataDir = dataDir;

            Text = "荒村尸潮 · 波次生存";
            ClientSize = new Size(1280, 720);
            MinimumSize = new Size(800, 450);
            StartPosition = FormStartPosition.CenterScreen;
            BackColor = Color.FromArgb(7, 11, 10);
            KeyPreview = false;
            try { Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath); }
            catch { }

            web = new WebView2();
            web.Dock = DockStyle.Fill;
            web.DefaultBackgroundColor = Color.FromArgb(7, 11, 10);
            Controls.Add(web);

            Load += OnLoad;
        }

        private static void Log(string message)
        {
            Boot.Log(message);
        }

        private void OnLoad(object sender, EventArgs e)
        {
            Log("Form loaded, creating WebView2 environment");
            string args = "--autoplay-policy=no-user-gesture-required";
            // 设 HUANGCUN_PC_DEBUG=1 时开放 9222 调试端口，方便自检截图；平时不开放
            if (Environment.GetEnvironmentVariable("HUANGCUN_PC_DEBUG") == "1")
            {
                args = args + " --remote-debugging-port=9222";
            }
            CoreWebView2CreationProperties props = new CoreWebView2CreationProperties();
            props.UserDataFolder = dataDir;
            props.AdditionalBrowserArguments = args;
            web.CreationProperties = props;

            web.CoreWebView2InitializationCompleted += delegate(object s, CoreWebView2InitializationCompletedEventArgs ce)
            {
                if (!ce.IsSuccess)
                {
                    Log("init completed with error: " + (ce.InitializationException == null ? "null" : ce.InitializationException.ToString()));
                    ShowError("WebView2 初始化失败，请先安装 Microsoft Edge WebView2 运行时。");
                    return;
                }
                Log("CoreWebView2 ready, browser=" + web.CoreWebView2.Environment.BrowserVersionString);
                try { BeginInvoke(new Action(Configure)); }
                catch (Exception ex) { Log("BeginInvoke failed: " + ex.Message); }
            };

            web.EnsureCoreWebView2Async(null).ContinueWith(delegate(System.Threading.Tasks.Task u)
            {
                if (u.IsFaulted)
                {
                    Log("EnsureCoreWebView2Async failed: " + u.Exception.GetBaseException());
                }
            });
        }

        private void Configure()
        {
            CoreWebView2 core = web.CoreWebView2;
            core.Settings.AreDefaultContextMenusEnabled = false;
            core.Settings.AreDevToolsEnabled = false;
            core.Settings.IsStatusBarEnabled = false;
            core.Settings.IsZoomControlEnabled = false;
            core.Settings.IsBuiltInErrorPageEnabled = false;
            core.Settings.AreBrowserAcceleratorKeysEnabled = true;

            core.SetVirtualHostNameToFolderMapping(
                "game.local", gameDir, CoreWebView2HostResourceAccessKind.DenyCors);

            core.ContainsFullScreenElementChanged += delegate(object s, object args)
            {
                SetFullscreen(core.ContainsFullScreenElement);
            };

            core.Navigate("https://game.local/index.html");
            Log("navigate game.local, gameDir=" + gameDir);
        }

        private void ShowError(string message)
        {
            try
            {
                BeginInvoke(new Action(delegate
                {
                    MessageBox.Show(this, message, "荒村尸潮", MessageBoxButtons.OK, MessageBoxIcon.Error);
                    Close();
                }));
            }
            catch { }
        }

        private void SetFullscreen(bool on)
        {
            if (fullscreen == on) return;
            fullscreen = on;
            if (on)
            {
                FormBorderStyle = FormBorderStyle.None;
                WindowState = FormWindowState.Maximized;
                TopMost = true;
            }
            else
            {
                TopMost = false;
                FormBorderStyle = FormBorderStyle.Sizable;
                WindowState = FormWindowState.Normal;
            }
        }

        protected override bool ProcessCmdKey(ref Message msg, Keys keyData)
        {
            if (keyData == Keys.F11)
            {
                SetFullscreen(!fullscreen);
                return true;
            }
            return base.ProcessCmdKey(ref msg, keyData);
        }
    }
}
