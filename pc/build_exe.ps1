$ErrorActionPreference = 'Stop'

# 单文件 exe：内嵌 WebView2 SDK 托管库＋原生加载器＋游戏页面，运行时释放到
# %LOCALAPPDATA%\HuangcunShichao 再加载，不依赖同目录任何额外文件。
$root   = 'C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat'
$proj   = Join-Path $root 'pc'
$vendor = Join-Path $proj 'vendor'
$csc    = 'C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe'
$html   = Join-Path $root 'zombie-garage-fps.html'
$ico    = Join-Path $root 'icon\zombie-village.ico'
$outExe = Join-Path $proj 'ZombieVillage.exe'

$coreDll = Join-Path $vendor 'Microsoft.Web.WebView2.Core.dll'
$wfDll   = Join-Path $vendor 'Microsoft.Web.WebView2.WinForms.dll'
$loader  = Join-Path $vendor 'WebView2Loader.dll'
foreach ($p in @($coreDll, $wfDll, $loader, $html, $ico)) {
  if (-not (Test-Path -LiteralPath $p)) { throw "缺少文件: $p" }
}

Write-Output '--- csc'
$compilerArgs = @(
  '/nologo',
  '/target:winexe',
  '/platform:anycpu',
  '/optimize+',
  "/out:$outExe",
  "/win32icon:$ico",
  "/resource:$html,index.html",
  "/resource:$coreDll,Microsoft.Web.WebView2.Core.dll",
  "/resource:$wfDll,Microsoft.Web.WebView2.WinForms.dll",
  "/resource:$loader,WebView2Loader.dll",
  "/r:$coreDll",
  "/r:$wfDll",
  '/r:System.dll',
  '/r:System.Core.dll',
  '/r:System.Drawing.dll',
  '/r:System.Windows.Forms.dll',
  (Join-Path $proj 'src\Program.cs')
)
& $csc @compilerArgs
if ($LASTEXITCODE -ne 0) { throw 'csc failed' }

Get-Item -LiteralPath $outExe | Select-Object FullName, Length
