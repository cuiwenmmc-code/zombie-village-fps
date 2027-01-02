# 荒村尸潮 · Zombie Village FPS

一个**单文件**的第一人称僵尸波次生存游戏。整个游戏（含 3D 引擎）都在 `zombie-garage-fps.html` 里，双击即可在浏览器游玩，也可以直接丢到任意静态服务器上。

- 画风：吉卜力动画电影风（低多边形 + 手绘感配色 + 柔和光照）
- 视角：第一人称，鼠标锁定视角（桌面）/ 屏幕滑屏（手机）
- 引擎：three.js r128（内嵌在 HTML 内，无需联网加载依赖）

## 直接下载

安装包不再放仓库里（体积大），统一在这里下载：

| 平台 | 在哪拿 | 说明 |
| --- | --- | --- |
| Windows | [itch 下载包](https://cuiwenmmc.itch.io/zombie-village) 里的 `ZombieVillage_v1.0.zip` → `ZombieVillage.exe` | 单文件 exe，双击即玩，约 2 MB，需要系统有 WebView2 运行时 |
| Android | 同一个 zip 里的 `ZombieVillage.apk` | 已签名，minSdk 24，零权限、纯离线，约 620 KB |
| iOS | itch 页面上单独的 `ZombieVillage-unsigned.ipa` | 未签名，需 Sideloadly 用自己的 Apple ID 重签后安装 |
| 任意平台（试玩） | [`web/index.html`](web/index.html) / [itch 免费 demo](https://cuiwenmmc.itch.io/zombie-village) / [GitHub Pages](https://cuiwenmmc-code.github.io/zombie-village-fps/) | 前 3 波免费 |
| 任意平台（完整） | [`zombie-garage-fps.html`](zombie-garage-fps.html) | 网页本体，浏览器直接打开，也可自行部署 |

三个原生包都是壳：把同一个 HTML 打进包里离线加载，所以玩法、画风、存档逻辑完全一致，改游戏只需改那一个 HTML。
本地重新打 exe / apk 跑 `pc\build_exe.ps1` 与 `android\build_android.ps1`；ipa 用 `python ipa\_rebuild_ipa.py` 把新 HTML 换进未签名包（App 是 WKWebView 壳，不重编译也能换）。

## 玩法速览

| 系统 | 说明 |
| --- | --- |
| 波次生存 | 每波僵尸数量递增，波间有补给休息时间 |
| 五种僵尸 | 步行者 / 疾行者 / 爬行者 / 尖啸者 / 重装巨尸 |
| 尸鸦 | 第 2 波起空中出现，盘旋—俯冲—拉升三态 AI |
| 三种武器 | 手枪 M1911、突击步枪 AR-15、霰弹枪 M870，数字键 1/2/3 或「换步枪」键切换 |
| 霰弹一枪毙命 | M870 只要有一发弹丸咬上，不论距离、部位、血量，一枪一个（含巨尸） |
| 弹药 | 备弹无限，但弹匣有限，必须换弹（三段式换弹动画） |
| 爆头 | 命中头部有伤害加成，命中生效有专属反馈 |
| 一键锁头 | 按瞄准键自动锁定最靠近准星的僵尸头部，按一次只锁一次 |
| 跳跃 / 闪避 | 空格跳跃，Shift 闪避（带无敌帧与冷却） |
| 宝箱（三种） | 每波村里散 3 只，装什么是生成时随机定的，光圈与箱扣颜色就是类型：金=弹匣装弹量 ×2、绿=防弹衣（生命上限 ×2，血条变 200）、橙=移速 ×2；三种都**只在本回合有效**，清关时自动失效 |
| 宝箱捡取 | 走到箱子上就自动捡起，不用按键（键盘 E 仍可手动开） |
| 脚步声 | 走路与跑步按踏出的距离踩点：鞋底沙沙 + 体重闷音，跑步更重更亮；踩进溪水里换成蹚水的溅水声 |
| 血液断肢 | 命中与死亡会留下血泊、断肢、残羽 |
| 地图 | 不规则村界、起伏地形、溪谷与木桥、房屋树木碰撞 |
| 自定义按键 | 设置里可拖动每个触屏按钮的位置，存 localStorage |
| 外接手柄 | Xbox / PS 标准布局即插即用（移动、视角、开火、举枪、跳、闪避、换弹、切枪、开箱、暂停） |
| 双手持枪 | 三把枪都是双手：手枪副手包住握把，步枪与霰弹枪副手托护木，抽拉泵护木时副手跟着走 |
| 开始菜单开关 | 「尸鸦」与「强制横屏」两个开关，关掉尸鸦后整局不刷 |
| 僵尸凶相 | 眼窝凹陷、斜眉压眼、獠牙、下巴血印、胸口破口、头随机歪 |
| 血盆大口 | 全员一张裂开的血口，嘴里深红发黑，舌头垂出嘴外 |
| 巨尸骨刺 | 两肩甲各扎三根带描边的骨刺，朝外上方挑 |
| 抽筋抖动 | 跑动时随机触发短促的肢体抽搐，四肢与头同时抖 |
| 尸王 | 每 3 波（第 3、6、9… 波）刷尸王，第 9 波起 2 只：5200 血、身高 8 米的人形巨尸头目，肩甲带骨刺、血盆大口，顶部专属血条，霰弹对它不再一枪毙命 |
| 尸王拔肢投掷 | 尸王每掉 10% 血，就把自己一条胳膊从肩膀上撕下来砸出去：断口溅血、胳膊高抛过顶再落下，命中扣 30 血并把人推开；扔出去的胳膊 3～5 秒后从断口重新长回来 |
| 尸王远程攻击 | 只打远程、不抓人：音波从胸口推开一层半球声压壳＋地面震环，最远推 8 米，波前扫过扣 22 血并把人推出去；尸王会贴近到 6 米多才站定绕圈放波 |
| 破土出场 | 地上的僵尸一律从土里钻出来：先陷在土中，带着土块和尘土往上顶，尸鸦仍从天上进 |
| 尸王独占波 | 有尸王的波次是单挑，整波只出尸王，不刷小怪与尸鸦 |
| 尸王波气氛 | 波起时天色压成黄昏、雾拉近、地面浮起一层尘雾，波结束渐变回白天 |
| 跳跃高度 | 起跳初速 9.05，实际跳高约 2.05 米（约为原来的两倍） |
| 跳跃越障 | 跳到矮障碍（草垛 / 木箱 / 矮石墙，约 1～1.2 米高）顶面之上就能直接跨过去，下落时还能踩在顶面站住；房屋、树干与村界依旧是挡墙 |
| 尸王咆哮 | 破门进场时一声压低的咆哮 + 镜头震动，击杀会有提示 |
| 尸王击杀奖励 | 放倒尸王回血 35，并在倒下位置必掉一只宝箱 |
| 尸王成长 | 尸王每现身一次就更强一档：血量 ×1.2、移速 ×1.1，逐次累计（第 1 次 5200 血 / 速 5，第 2 次 6240 / 5.5，第 3 次 7488 / 6.05…），出场提示会写明「第 N 次现身 · 血 ×x.xx · 速 ×x.xx」 |
| 存档读档 | 暂停界面点「保存进度」存下当前波次、血量、弹药、位置与尸王次数；存档存在浏览器本地，开始界面出现「读取存档 · 第 N 波」，读档后从该波开头续打 |
| 无限关卡 | 关卡不封顶，一律从第 1 关开打，一直往后推（选关已取消，想跳关只能靠存档） |
| 僵尸低吼 | 附近的僵尸会不定时从喉咙里挤出一声低吼：普通僵尸 78～112Hz 的干哑锯齿轮廓，带高八度沙音与气声，偶尔半途再补一声更低的；尸王更沉更闷（44～54Hz），叫的时候镜头跟着震一下 |
| 数值随关卡递增 | 每往一关，普通僵尸血量 ×1.085、移速 ×1.025、伤害 ×1.03 累计（分别封顶 8 倍 / 1.75 倍 / 2.6 倍）；同屏上限 +1 只／两关、出土间隔 −0.03 秒，一关最多 120 只；开局横幅会写「强度 ×x.xx」 |
| 尸王上限 | 尸王的现身成长封顶：血量最多 ×12（62400 血）、移速最多 ×3（15） |
| 踢腿踹飞 | `F`（手柄 R3、手机右侧「踢」键）：一条腿从画面下方抬起，把正前方扇面上的僵尸整只踹飞 8 米，空中翻着跟头落地，冷却 1.1 秒；**纯击退、不掉血、不给分** |
| 中英文切换 | 左上角 `EN / 中文` 按钮，或直接按 `L` 键（指针锁定时也生效）；界面、横幅、击杀提示、宝箱与尸王文案全部切换，选择存在 localStorage，刷新后保持 |
| 操作说明 | 开始界面「操作说明」按钮单独弹出一页：移动、射击、切枪、装填、敌种、宝箱、手柄映射全在里面，点任意处或按 Esc 关闭；开始面板本身只留标题、两个开关、开始按钮和操作说明按钮 |

## 操作

**桌面**

- `W A S D` 移动，`Shift` 疾跑 / 闪避，`空格` 跳跃
- 鼠标移动转视角，左键射击，右键 / `Q` 瞄准
- `R` 换弹，`1` `2` `3` 切枪，`F` 踢腿，`Esc` 暂停（宝箱踩上去就自动捡，`E` 也能手动开）

**手机 / 平板**

- 左侧虚拟摇杆移动，右半屏滑动转视角
- 右下角「开火 / 瞄准 / 换弹 / 换枪 / 跳 / 闪避 / 踢」按钮
- 宝箱直接走上去就捡起来，不用点

## 运行方式

直接双击 `zombie-garage-fps.html`，或用任意静态服务器托管：

```bash
python -m http.server 8080
# 浏览器打开 http://localhost:8080/zombie-garage-fps.html
```

线上站点：GitHub Pages（`https://cuiwenmmc-code.github.io/zombie-village-fps/`，源在 `docs/`）与豆包页（见下方「线上地址」）。原来的 Cloudflare Pages 项目 `huangcun-fps` 已按你的要求删除，域名已下线；要再部署就新建一个项目跑 `npx wrangler@3 pages deploy docs --project-name <名字> --branch main`。

## iOS 离线 App（ipa）

`ios/` 是一个极薄的 UIKit + WKWebView 壳：把 `zombie-garage-fps.html` 当作本地 `index.html` 打进 App 包，用 `loadFileURL` 加载，**全程离线、不请求任何网络**。

- 竖屏锁死为横屏，隐藏状态栏与底部小白条，WebView 关掉滚动与回弹，页面不会被拖着上下滑
- `AVAudioSession` 设为 `.playback`，所以静音拨片拨到静音时游戏音效照样出（脚步、低吼、枪声都是 WebAudio 实时合成）
- 没有图标资源以外的第三方依赖，包体就是 HTML 那 800 多 KB

本机是 Windows，编不了 iOS，所以走 GitHub Actions 的 macOS runner 出**未签名 ipa**：

```bash
# 工程文件由 XcodeGen 生成，xcodeproj 不入库
cd ios && xcodegen generate
# 不签名编译
xcodebuild -project ZombieVillage.xcodeproj -scheme ZombieVillage \
  -configuration Release -sdk iphoneos -derivedDataPath build \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" build
# Payload/*.app 压成 ipa
mkdir -p out/Payload && cp -R ios/build/Build/Products/Release-iphoneos/ZombieVillage.app out/Payload/ && (cd out && zip -qry ZombieVillage-unsigned.ipa Payload)
```

把 `zombie-garage-fps.html`、`ios/`、或流水线本身推到 main，`.github/workflows/build-ipa.yml` 会在 macos-15 上构建，产物上传为 Actions artifact。仓库里不再存 ipa（安装包已按要求从仓库移除）；本机另一个更快的办法是 `python ipa\_rebuild_ipa.py` —— App 是 WKWebView 壳，直接替换包内的 `index.html` 就能换版本，不用重编译。

**安装方式**：ipa 未签名，不能直接装。用 Windows 上的 Sideloadly（或 AltStore）填自己的 Apple ID 重签后装进手机；免费开发者 ID 签的 App 7 天过期，到期重新签一次即可。装完第一次打开前，iOS 设置 → 通用 → VPN与设备管理 里信任证书；iOS 16 及以上还要在 隐私与安全性 → 开发者模式 打开开关并重启一次。

## 图标

- `icon/game-icon-1024.png`：1024 方形主图，吉卜力手绘风的僵尸正面大头（凹眼窝、发亮瞳、獠牙、下巴血迹），纸纹与铅笔排线都是画出来的
- `ios/ZombieVillage/Assets.xcassets/AppIcon.appiconset/icon-1024.png`：iOS 用的同一张图，工程里按单尺寸（universal 1024）声明，装到手机上桌面显示的就是它
- `icon/zombie-village.ico`：多尺寸 Windows 图标（256/128/64/48/32/16），给桌面快捷方式用
- `android/res/mipmap-*` + `mipmap-anydpi-v26/ic_launcher.xml`：安卓那边用的是自适应图标（深墨绿底 + 圆角僵尸头像前景），老系统走 mdpi～xxxhdpi 五档位图

## Android 离线 APK

`android/ZombieVillage.apk` —— 装到手机上点开就是游戏，**AndroidManifest 里一个权限都没申请**（连 INTERNET 都没有），所有资源都在包里，断网、飞行模式照玩。

- 壳：原生 `Activity` + `WebView`，`file:///android_asset/index.html` 加载打进 assets 的游戏本体，JS / DomStorage / 本地文件访问全开
- 全屏沉浸（隐藏状态栏与导航栏，失焦后自动恢复），屏幕常亮，锁横屏（跟随左右方向）
- 返回键改成给页面派发 `Escape`，也就是呼出暂停菜单，而不是直接退出
- 包信息：`com.cuiwen.zombievillage`，minSdk 24（Android 7.0）／targetSdk 34，v2+v3 签名，约 600 KB

本地没有 Android Studio，所以用 aapt2 + javac + d8 + zipalign + apksigner 手工串的流水线，脚本是 `android/build_android.ps1`，重复打包直接跑它：

```powershell
cd android && powershell -File build_android.ps1
```

它会把 `zombie-garage-fps.html` 复制进 `assets/index.html`（打包记得先重新跑一次，避免打进旧版），再编译 `res/`、编 Java、压 dex、对齐、签名，最终产出 `android/ZombieVillage.apk`。

**安装**：手机上允许「安装未知来源应用」后直接点 APK 装。签名用的是自签证书（`android/release.keystore`，密码 `android`，别名 `zombie`），以后重新打包只要还用它，就能覆盖升级、不用先卸载。

## Windows 桌面版（单文件 exe）

`pc/ZombieVillage.exe` —— 双击直接开一个游戏窗口，**1.9 MB 单文件，不需要装任何东西、不联网**。

- 壳：.NET Framework 4.8 的 WinForms 窗口 + 微软 WebView2 控件（Chromium 内核，跑得动 WebGL，才撑得起 three.js）
- 游戏本体以资源形式编译进 exe，启动时释放到 `%LOCALAPPDATA%\HuangcunShichao\game\index.html`，用 WebView2 的虚拟主机映射成 `https://game.local/index.html` 再加载——这样有正常的安全来源，localStorage 存档和按键布局才存得住
- WebView2 的两个托管 DLL 和原生加载器也内嵌在 exe 里，启动时释放到同目录并 `SetDllDirectory` 定位，所以外壳本身是真正的一个文件
- 加了 `--autoplay-policy=no-user-gesture-required`，进游戏就有声音，不用先点一下页面
- 窗口标题带游戏图标；`F11` 全屏／还原，`Alt+F4` 退出；游戏里按 `Esc` 出暂停菜单

编译只需要系统自带的 .NET Framework 编译器，不用装 Visual Studio：

```powershell
cd pc && powershell -File build_exe.ps1
```

脚本用 `csc.exe /win32icon` 打图标、`/resource` 内嵌 HTML 与 SDK 库。依赖的 WebView2 SDK 二进制固化在 `pc/vendor/`，仓库里就够编译。

**前提**：系统里有 WebView2 运行时（Win11 自带，Win10 装了新版 Edge 就有）。跑 `pc/verify_cdp.py` 可以做自检——它会开 9222 调试端口连进去，检查 canvas／WebGL／localStorage 并截一张图。

## 目录

```
zombie-garage-fps.html   游戏本体（单文件，内嵌 three.js）
pc/                      Windows 单文件 exe 的工程与打包脚本
ios/                     iOS 壳工程（XcodeGen，出未签名 ipa）
android/                 Android 壳工程与打包脚本（出已签名 apk）
ipa/                     ipa 换包脚本（安装包本身不入库，产物在 itch）
icon/                    图标源文件与生成脚本
.github/workflows/       macOS runner 编 ipa 的流水线
*.png                    各系统实机截图（见下方）
README.md
```

## 截图

| 文件 | 内容 |
| --- | --- |
| `PC版_运行截图.png` | Windows exe 启动后的游戏窗口 |
| `安卓桌面图标.png` | 安卓自适应图标在圆形遮罩启动器下的效果 |
| `游戏图标.png` | 图标主图（吉卜力风僵尸大头） |
| `荒村村庄画面.png` | 村庄全景与整体画风 |
| `荒村地形起伏.png` | 起伏地面与溪谷 |
| `溪谷木桥.png` | 溪流上的木桥 |
| `桥上站姿.png` | 站在桥面（碰撞与站立） |
| `房屋树木碰撞.png` | 房屋与树木不可穿过 |
| `五种僵尸.png` | 五类僵尸同框 |
| `尸鸦盘旋.png` | 尸鸦在村子上空盘旋 |
| `僵尸多色.png` | 僵尸皮肤的多套配色 |
| `血液断肢.png` | 血液与断肢效果 |
| `霰弹枪.png` | 霰弹枪与多弹丸散布 |
| `霰弹一枪毙命.png` | 霰弹一发把巨尸爆头放倒 |
| `换弹动作.png` | 三段式换弹 |
| `跳跃闪避按键.png` | 跳跃与闪避 |
| `跳跃越过矮墙.png` | 跳到矮石墙顶面之上，直接跨过去 |
| `关卡输入.png` | 开始界面直接输入关数（第 12 关 · 尸王，输入框标红） |
| `高关卡尸群.png` | 第 20 关：剩余 65 只、僵尸成堆压上来 |
| `三种宝箱.png` | 踩到弹匣箱：提示「弹匣扩容」、弹药变 24、右上角挂着「弹匣×2 本回合」 |
| `宝箱三色.png` | 三只箱子并排：绿=防弹衣、橙=疾行靴、金=弹匣扩容 |
| `踢腿踹飞.png` | 抬腿把三只僵尸同时踹离地面，提示「踹飞 3 只」、生命不掉 |
| `踹飞八米.png` | 被踹飞的僵尸在空中翻滚着往远处飞 |
| `站上草垛顶.png` | 落地踩在草垛顶面站住 |
| `按键布局编辑.png` | 设置里拖动按键位置 |
| `点这里开箱.png` | 旧版宝箱与开箱提示（现已改为踩上去自动捡） |
| `点一下就开箱.png` | 旧版开箱成功画面 |
| `僵尸造型_五种.png` | 吉卜力风重绘后的五种僵尸 |
| `僵尸更凶_五种.png` | 更凶一轮：凹眼窝、斜眉、獠牙、胸口破口 |
| `僵尸面孔_獠牙.png` | 单只僵尸正面特写 |
| `僵尸血盆大口.png` | 血盆大口与垂出的舌头 |
| `巨尸骨刺.png` | 巨尸肩甲骨刺与胸前血口 |
| `主角的手_霰弹枪.png` | 主角手部与枪械统一画风 |
| `双手持枪_霰弹枪.png` | 副手托在泵护木上 |
| `双手持枪_步枪.png` | 副手托护木、小臂垂出画面 |
| `双手持枪_手枪.png` | 双手叠握枪把 |
| `尸王人形八米.png` | 8 米高人形尸王与房屋的比例 |
| `开始菜单_无选关.png` | 现在的开始菜单：只剩「尸鸦」「强制横屏」两个开关＋「点击开始游戏」「操作说明」 |
| `开始菜单_操作说明.png` | 精简后的开始菜单：开始 / 读档 / 操作说明（选关已取消） |
| `操作说明面板.png` | 单独弹出的操作说明页 |
| `暂停存档.png` | 暂停界面保存进度与存档提示 |
| `尸王投掷断肢.png` | 尸王撕下自己的胳膊高抛砸向玩家，断口露骨 |
| `尸王降临.png` | 尸王与普通僵尸同框（旧版 6.3 倍身形） |
| `尸王音波.png` | 尸王推开的半球音波与地面震环 |
| `尸王音波命中.png` | 音波声压壳推到跟前、地面震环外扩 |
| `尸王移速5.png` | 移速 5 的尸王与房屋的比例 |
| `音波八米.png` | 8 米音波壳推到脚下 |
| `尸王血条.png` | 尸王顶部血条随伤害下降 |
| `尸王奖励.png` | 击杀尸王回血 35 并掉落宝箱 |
| `尸王独占一波.png` | 尸王波只出尸王（第 3 波） |
| `僵尸破土而出.png` | 游尸半身陷在土里往外顶，土块四溅 |
| `尸王破土而出.png` | 尸王从地里拱起来（黄昏天色） |
| `尸王波_天色压暗.png` | 尸王波黄昏天色与地面尘雾 |
| `开始菜单_按钮在横屏开关下.png` | 开始按钮移到强制横屏开关下方 |
| `尸鸦开关.png` / `尸鸦开关_关闭.png` | 开始菜单的尸鸦开关 |
| `横屏开关_开.png` / `横屏开关_关.png` | 强制横屏开关 |
| `桌面菜单_开关.png` | 桌面端两个开关的位置 |
| `手柄支持.png` | 外接手柄识别与按键映射 |
| `僵尸群逼近.png` | 一波僵尸压上来 |

## 说明

纯前端、无后端、无账号系统，全部状态保存在内存（按键布局、尸鸦 / 横屏开关与存档存 localStorage）。素材全部由代码生成（几何体 + 程序化贴图 + WebAudio 合成音效），无外部资源依赖。
## 试玩版与发售（itch.io）

网页版现在只免费放到第 3 波。第 3 波清空后会弹出购买闸门，第 4 波起（尸王、无限递增）需要买完整版。

| 用途 | 文件 | 说明 |
| --- | --- | --- |
| 免费试玩（HTML5） | [`web/index.html`](web/index.html) ／ [`steam/itch/ZombieVillage_demo_html5.zip`](steam/itch/ZombieVillage_demo_html5.zip) | 前 3 波免费，第 4 波前弹购买层，上传到 itch 当 "Play in browser" 用 |
| 付费完整包 | [`steam/itch/ZombieVillage_v1.0.zip`](steam/itch/ZombieVillage_v1.0.zip) | exe + apk + 完整网页版 + 说明，itch 定价 $2 |
| 页面素材 | [`steam/itch/cover_630x500.png`](steam/itch/cover_630x500.png)、`steam/itch/screenshots/` | 封面 1260×1000、6 张 1920×1080 实机截图 |
| 上架文案 | [`steam/itch/itch页面文案.md`](steam/itch/itch页面文案.md) | 中英双语文案、10 个标签、定价与上传顺序 |

试玩版由 [`web/build_demo.py`](web/build_demo.py) 从完整版 `zombie-garage-fps.html` 自动生成：注入购买闸门层、在第 4 波前拦 `startWave()`、波间休息结束改走 `demoGate()`。改完完整版跑一次脚本即可同步试玩版：

```
cd web && python build_demo.py
```

闸门验收脚本：[`web/_test_gate.py`](web/_test_gate.py)（模拟打完第 3 波，验证第 4 波被拦、购买层自动弹出、强开也无效）。
## 线上地址

| 站点 | 地址 | 内容 |
| --- | --- | --- |
| GitHub Pages（免费试玩） | https://cuiwenmmc-code.github.io/zombie-village-fps/ | 试玩版，前 3 波免费，第 4 波弹购买层；源文件在 docs/index.html（同步自 web/index.html） |
| 豆包线上页（免费试玩） | https://4muvmv8mypr4s.doubao.link/app/app_17n0gh5tysn | 同上，试玩版；更新用 `lark-cli html +publish --file-path ./index.html --app-id app_17n0gh5tysn` |
| itch.io（付费 $2 + 免费 demo） | https://cuiwenmmc.itch.io/zombie-village | `ZombieVillage_v1.0.zip`（exe + apk + 完整网页版，付费）、`ZombieVillage-unsigned.ipa`（iOS，付费）、`ZombieVillage_demo_html5.zip`（free demo，可免费下载） |
| Cloudflare Pages | 已删除 | 原 `huangcun-fps.pages.dev` 按你要求删除，域名已下线（530） |

改试玩版后要更新线上：`cd web && python build_demo.py`，再把 `web/index.html` 覆盖到 `docs/index.html`、push，然后跑 lark-cli 命令。

## 中英文切换

语言块是独立的一段，源文件在 [`web/i18n_block.html`](web/i18n_block.html)（按钮 `#langBtn` + 样式 + 语言引擎，约 17 KB），由 [`web/_patch_i18n.py`](web/_patch_i18n.py) 幂等注入到完整版 `</body>` 前。引擎不动游戏逻辑，只遍历 DOM 文本节点：中文原文存 `node.__zh`，按「精确 → 去空白归一 → 全去空白」三级查表翻译，并用 `MutationObserver` 覆盖后续动态文案（击杀提示、横幅、宝箱 toast、增益条）；切回中文就是把 `__zh` 写回。

```powershell
cd web
python _patch_i18n.py   # 改完 i18n_block.html 后重新注入
python _test_lang.py    # 切 EN 后扫描残留中文 + 截图验收
```

语言选择存 `localStorage['hv_lang']`（`zh` / `en`），`document.documentElement.lang` 同步，`document.title` 也一起换（`荒村尸潮 · 试玩版` ↔ `ZOMBIE VILLAGE · FREE DEMO`）。
