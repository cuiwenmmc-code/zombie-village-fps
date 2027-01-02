# 《荒村尸潮》Steam 上架资料

整理时间：2027-01-02　对应版本：`zombie-garage-fps.html`（单文件）+ `pc/ZombieVillage.exe`（Windows 构建）

---

## 一、先说定价这件事

**国区 ¥1 填不进去。** Steam 有硬性的最低价格门槛：任何产品的基础价格必须 ≥ 0.99 美元档位按推荐汇率折算出来的价格，人民币区这一档是 **¥6**；最低成交价是它的 50%，也就是 **¥3**（打折最低只能到 ¥3）。在 Steamworks 定价工具里输入 ¥1，工具会直接拦下来。

| 项目 | 数值 |
| --- | --- |
| 国区最低基础价 | ¥6 |
| 国区最低成交价（折后） | ¥3 |
| 首发折扣上限 | 40%（¥6 → ¥3.6，不触底） |
| Valve 分成 | 30%，到手约 ¥4.2／份（税前、未扣退款） |
| 回本 $100 上架费所需流水 | 调整后总收入 $1,000，≈ ¥7,200，≈ 国区 1,200 份 |
| 若真按 ¥1 算（假设允许） | 到手 ¥0.7／份，要 1 万份才够 $1,000 |

**建议**：国区定 **¥6**（就是最低档），美区 $0.99，其余 33 个币种用 Steamworks 的「多变量转换」一键铺开。首发做 7 天 40% 折扣（¥3.6），既有"便宜"的体感，又不会触及 ¥3 的成交下限。

---

## 二、上架必经流程与时间

| 顺序 | 事项 | 说明 | 时间 |
| --- | --- | --- | --- |
| 1 | 注册 Steamworks、签 NDA 与《Steam 分销协议》 | 必须用真实法定姓名或公司，不能用昵称 | 当天 |
| 2 | 支付 Steam Direct 费 $100／每款应用 | 不可用 Steam 钱包余额；不可退，流水到 $1,000 后返还 | 当天 |
| 3 | 银行信息、税务问卷、身份验证 | 银行账户户名须与法定名称一致；税务第三方核验最长 30 天 | 1–30 天 |
| 4 | 建应用、填商店页、设价格 | 需 capsule 图、≥5 张截图、预告片、描述 | 2–5 天 |
| 5 | 商店页提交审核 | Valve 说 1–5 个工作日 | 3–5 天 |
| 6 | 页面通过后发「即将推出」 | 必须公开 ≥2 周才能发售 | 14 天 |
| 7 | 用 SteamPipe 上传 Windows 构建并提交构建审核 | 构建须"接近最终版"，商店页写的功能都得在包里 | 3–12 天 |
| 8 | 自己点绿色「发行应用」按钮 | 审核通过不会自动发售 | 你决定 |

**倒推**：今天付 $100 → 21 天等待期到 **2027-01-23**；商店页若在 1/5 提交、1/10 过审上线「即将推出」，2 周后 **1/24** 满足条件。最快 **2027 年 1 月下旬**能发售，稳妥按 **2 月上旬**排。

---

## 三、上架前必须解决的两个技术问题

1. **WebView2 依赖**。现在 exe 依赖系统里已装 WebView2 运行时（Win11 自带，Win10 装过新版 Edge 才有）。Steam 玩家机器千奇百怪，必须二选一：
   - 用 WebView2 的 **Fixed Version 运行时**（约 150 MB）打进安装包，彻底不依赖系统；
   - 或在安装器里跑 Evergreen Bootstrapper 在线装（但 Steam 版要求离线可玩，不推荐）。
   推荐第一种：Steam 的 depot 上传不心疼体积。
2. **Steam 启动参数**。Steam 启动游戏时会传 `-appid` 之类参数，exe 要忽略未知参数直接进游戏；另外存档路径要落在 `%LOCALAPPDATA%`（现在已经在），别写进安装目录，否则 Steam 云同步和更新会冲突。

---

## 四、商店页文案（可直接粘贴）

### 简体中文

**名称**：荒村尸潮
**英文名**：Zombie Village FPS
**简短描述（≤300 字符）**

> 手绘动画风的第一人称僵尸波次生存射击。村庄、溪谷、木桥都在一张地图上，僵尸从土里钻出来，每 5 波来一只八米高的尸王，靠音波和拔下的断肢砸你。三把手枪步枪霰弹，弹匣有限，自己换。

**详细描述**

```
你在一片画出来的村庄里，守到最后一波。

《荒村尸潮》是一把枪、一座荒村、和永远不知从哪儿钻出来的尸群。整个游戏只有一张地图，但它够大：房屋、草垛、溪谷、木桥、树丛，僵尸会从你脚边的泥土里顶出来。

■ 波次生存
每波数量递增，波间留补给时间。关卡无限，数值随波数一直往上爬——你能撑多远只是时间问题。

■ 五种僵尸 + 尸王
步行者、疾行者、爬行者、尖啸者、重装巨尸各有一套 AI。每 5 波尸王降临：八米高、由多具尸体拼成、每一块都在扭。它会用 8 米范围的音波压你，也会从自己身上拔下一截断肢砸过来——每掉 10% 血就扔一次。

■ 三把枪，都要换弹
M1911 手枪、AR-15 步枪、M870 霰弹枪。备弹无限，弹匣有限。M870 只要有一发弹丸咬上，不论距离部位血量，一枪一个。

■ 能跳、能踹
跳跃可以越过矮墙、草垛、溪谷。被逼到墙角时用踢腿把面前的僵尸踹飞 8 米——不造成伤害，只为换一口气。

■ 三种宝箱
弹匣容量 ×2、血量 ×2、移速 ×2，本回合有效。碰到就捡，开到什么看运气。

■ 手绘动画风
铅笔笔触、纸纹、排线，低多边形几何配柔和光照。不是写实恐怖，是那种越看越不对劲的动画片。

■ 三种玩法入口
键盘鼠标、手机触屏（按键位置可自定义）、Xbox / PS 手柄即插即用。

■ 存档
暂停界面存档，开始界面读档。掉了不白打。
```

**标签**：第一人称射击、僵尸、生存、波次防守、动作、独立、单人、恐怖（轻度）、低多边形

**系统需求**

| | 最低配置 | 推荐配置 |
| --- | --- | --- |
| 系统 | Windows 10 64 位 | Windows 10 / 11 64 位 |
| 处理器 | Intel Core i3-6100 / AMD FX-6300 | Intel Core i5-8400 / AMD Ryzen 5 2600 |
| 内存 | 4 GB | 8 GB |
| 显卡 | 支持 WebGL 2.0 的集显 | GTX 1050 / RX 560 及以上 |
| 存储 | 1 GB 可用空间 | 1 GB 可用空间 |
| 附注 | 需 64 位处理器与系统 | — |

### English

**Short description**

> A hand-drawn first-person zombie wave shooter. One village, one map — houses, a creek, a wooden bridge — and dead things pushing up through the soil at your feet. Every fifth wave brings an eight-meter king made of stitched bodies that screams and throws its own limbs at you.

**About This Game**

```
Hold a drawn village until the last wave.

Zombie Village FPS is one gun, one village, and a horde that never comes from where you expect. A single map — but a big one: houses, haystacks, a creek valley, a wooden bridge, thickets. Zombies burst up out of the dirt right beside you.

■ Wave survival
Each wave is bigger. Supply breaks in between. Waves never end; the numbers just keep climbing.

■ Five zombie types + the King
Walkers, runners, crawlers, screamers and armored brutes, each with its own AI. Every fifth wave the King arrives: eight meters tall, built from several bodies, every piece of it twitching. It crushes you with an 8-meter sound wave and rips a limb off its own body to hurl at you — once for every 10% of health it loses.

■ Three guns, all of them reload
M1911, AR-15, M870. Unlimited reserve, limited magazines. One pellet from the M870 kills anything at any range, any body part.

■ Jump and kick
Jump clears low walls, haystacks and the creek. When a corner closes in, kick whatever is in front of you eight meters away — no damage, just breathing room.

■ Three chests
Double magazine, double health, double speed — for this run only. Touch to pick up, contents are random.

■ Hand-drawn animation look
Pencil strokes, paper grain, hatching, low-poly geometry under soft light. Not photoreal horror — the kind of cartoon that slowly stops feeling friendly.

■ Three ways to play
Keyboard and mouse, touch screen with movable buttons, Xbox / PS gamepad plug-and-play.

■ Saving
Save from the pause menu, load from the start screen.
```

---

## 五、素材清单（Steam 强制，缺一个过不了审）

| 素材 | 规格 | 现状 |
| --- | --- | --- |
| 主宣传图 Header capsule | 460×215 | 待做 |
| 小宣传图 Small capsule | 231×87 | 待做 |
| 大宣传图 Main capsule | 616×353 | 待做 |
| 竖版宣传图 Vertical capsule | 748×896 | 待做 |
| 库页图 Library capsule | 600×900 | 待做 |
| 库页主图 Library hero | 3840×1240 | 待做 |
| 库页 Logo | 透明 PNG，1280×720 内 | 待做 |
| 截图 | ≥5 张，1920×1080，纯游戏画面、无 UI 外文字 | 需按 1920×1080 重出（现有 1200×750 偏小） |
| 预告片 | 30–60 秒，1920×1080 | 待做（可先用游戏录屏剪） |
| 图标 | 已有 `icon/game-icon-1024.png` | 完成 |

---

## 六、SteamPipe 上传要点

1. 下载 `steamcmd`，用拥有该应用权限的 Steamworks 账号登录（会要 Steam Guard 码）。
2. 建 `scripts/depot_build.vdf`：`AppID` 占位、`DepotID` 占位、`ContentRoot` 指向一个干净目录（只放 exe、WebView2 Fixed 运行时、必要 dll，别把源码和截图塞进去）。
3. `steamcmd +login <账号> +run_app_build ../scripts/app_build.vdf +quit`。
4. 回 Steamworks 后台把该构建设为默认分支，点「设为可审核」，再用 Steam 客户端实际启动玩满 5 分钟，然后提交构建审核。

**depot 目录只放运行需要的东西**：`ZombieVillage.exe`、WebView2 Fixed Version 运行时目录、许可文件。源码、`pc/_sdk/`、截图一律不进 depot。

---

## 七、还差什么（按优先级）

1. **你的 Steamworks 账号 + $100**——这一步只能你本人做，涉及实名、银行卡、税务。
2. **capsule 五张图 + 库页素材**——我可以用现有图标与游戏画面出全套。
3. **1920×1080 的 5 张截图**——需要把游戏在 1920×1080 下重跑一遍截图。
4. **一段 30–60 秒预告片**——录屏 + 剪辑。
5. **WebView2 Fixed Version 运行时**并入安装包，改掉系统依赖。
