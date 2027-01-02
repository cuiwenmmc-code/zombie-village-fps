# itch.io 上架素材包 · 荒村尸潮 / ZOMBIE VILLAGE

所有东西都在这个文件夹里，照着填就行。

| 文件 | 用途 |
| --- | --- |
| `cover_630x500.png` | itch 项目封面（1260×1000，按 2 倍图上传，页面里显示 630×500） |
| `screenshots/01_荒村远景.png` … `06_暂停存档.png` | 6 张 1920×1080 截图，全部实机画面 |
| `ZombieVillage_demo_html5.zip` | **免费试玩版**（前 3 波），上传为 HTML、页面里直接在线玩 |
| `ZombieVillage_v1.0.zip` | **付费完整版**下载包（exe + apk + 网页版 + 说明，1.5 MB） |
| `说明.txt` | zip 里的玩家说明，改内容时改这个再重打包 |

> 试玩版源码在仓库根目录 `web/`：`web/build_demo.py` 从完整版
> `zombie-garage-fps.html` 生成 `web/index.html`，闸门在第 4 波开始前弹出。

---

## 一、英文页面文案（itch 主要面向英文用户，建议这套放主位）

**Title**

```
ZOMBIE VILLAGE
```

**Project headline / 副标题（Short description，会显示在封面下方）**

```
A first-person zombie wave shooter that runs completely offline. Endless waves, a stitched 8-meter zombie king, and three kinds of round-only power-up chests.
```

**Description（正文，直接整段粘进 itch 的编辑器，Markdown 可用）**

```markdown
**ZOMBIE VILLAGE** is a hand-drawn first-person wave shooter set in a quiet village that
is no longer quiet. No story cutscenes, no tutorials — you spawn on the road with a pistol,
the first wave starts howling, and everything after that is how long you last.

**The first 3 rounds are free, right here in your browser.** Once round 3 is cleared the
demo stops and asks you to buy the full version — everything from round 4 on, the Kings,
the endless scaling, is in the paid build.

### What it is

- **Endless waves.** Every wave adds more, tougher, faster zombies. There is no final level.
  The round counter in the corner only goes up.
- **Six zombie types.** Shamblers, runners, crawlers, screamers, brutes — and every third
  wave, the King.
- **The King.** Eight meters tall, built out of several zombies stitched together, every
  one of them still twitching independently. Its sonic scream hits everything within
  8 meters for 22 damage. Every 10% of health it loses, it tears a limb off its own body
  and throws it at you for 30. Each time it returns it comes back with +20% health and
  +10% movement speed.
- **Three power-up chests.** Ammo crate (magazine size ×2), body armor (max health ×2),
  running shoes (movement speed ×2). They spawn at random, walk over them to grab them,
  and they only last for the current round.
- **Headshots matter.** Aim assist locks onto the nearest zombie's head when you raise the
  gun; headshots pay extra and pop a callout over the corpse.
- **Kick.** A kick that launches whatever is in front of you 8 meters backwards. Zero damage.
  Purely for making room.

### Controls

Keyboard & mouse: WASD move, mouse look, LMB fire, RMB aim, R reload, 1/2/3 or Q switch
weapon (M1911 / AR-15 / M870), Space jump, C or X dodge, **F kick**, E open chest, Esc pause.

Touch: drag the left half of the screen to move, the right half to look, on-screen buttons
for fire / reload / kick. Button positions can be dragged anywhere in the settings.

Gamepad: Xbox and PlayStation layouts, standard mapping (RT fire, A jump, B dodge,
X reload, Y weapon, R3 kick, Start pause).

### About this build

One HTML file with three.js embedded — the whole game is a single document, no external
requests, no telemetry. The download contains:

- `ZombieVillage.exe` — Windows, double-click to play, no install (needs the WebView2
  runtime that ships with Windows 10/11).
- `ZombieVillage.apk` — Android, zero permissions, fully offline, launcher icon included.
- `index.html` — the browser build, works in Chrome / Edge / Safari with no internet.
- `说明_README.txt` — the same instructions in Chinese.

Made solo. Pencil-and-watercolor art direction, hand-drawn textures, real-time synthesized
footsteps and zombie growls. Bugs and requests: leave a comment.
```

**Tags（itch 的 tag 一栏，一行一个，最多 10 个）**

```
first-person
zombie
survival
wave-based
shooter
horror
fps
singleplayer
offline
low-poly
```

**Classification / 分类**：Genre → Action；Made with → 留空或填 `HTML5`

**Pricing**

- 项目类型必须选 **Downloadable**（HTML 内嵌项目在 itch 上只能收捐赠，收不了钱）。
- 定价：**`$2.00`**。想给个低价入口就用 **"$2 or donate"**（随你付，建议价 $2）。
- 试玩版是 HTML 内嵌的那个包，它在 itch 上只能当"免费试玩"，不产生收入；
  收钱靠的是勾了 "downloaded by players" 的那个 `ZombieVillage_v1.0.zip`。
- 到手账：itch 每笔抽 `$0.30 + 2.9%`，$2 一笔手续费 $0.358，实际到手约 **$1.64**；
  再扣你自定的分成（默认 10%）后约 **$1.47**。$2 这个价位手续费占比降到 18%，
  比 $1 划算得多（$1 时手续费就吃掉 36%）。

---

## 二、中文页面文案（同一页面往下加一段，或者做中文版块）

**标题**

```
荒村尸潮 ZOMBIE VILLAGE
```

**一句话**

```
完全离线可玩的第一人称僵尸波次生存：无限波次、8 米高拼合尸王、三种只在本回合生效的宝箱。
```

**正文**

```markdown
村子本来是安静的。现在不是了。

你端着一把手枪站在土路上，第一波僵尸从房子后面拐出来，之后的一切就是你还能撑多久。

**前面 3 波免费，就在下面直接玩。** 第 3 波清完试玩就停，会提示购买完整版 —— 第 4 波
往后、尸王、无限递增的那些，都在付费版里。

### 里面有什么

- **无限波次**：每一波更多、更硬、更快，没有终点关卡，右上角的 ROUND 只会往上加。
- **六种僵尸**：游尸、疾尸、爬尸、嚎尸、巨尸，以及每 3 波降临一次的**尸王**。
- **尸王**：身高 8 米，由多具僵尸拼合而成，身上每一具都在自己扭动。8 米内音波攻击扣
  22 点血；每掉 10% 血就从自己身上拔下一截断肢砸过来，扣 30 点。它每次再出现，
  血量 +20%、移速 +10%。
- **三种宝箱**：弹匣（装弹量 ×2）、防弹衣（血量上限 ×2）、跑鞋（移速 ×2）。
  随机刷在地上，走过去就捡到，只在本回合有效。
- **爆头加分**：举枪自动锁最近僵尸的头部，打中头顶会跳击杀提示。
- **踢腿**：把面前的敌人踹飞 8 米，不掉血，纯用来清场。

### 操作

键鼠：WASD 移动，鼠标转身，左键开火，右键举枪，R 换弹，1/2/3 或 Q 切枪，
空格跳，C/X 闪避，**F 踢腿**，E 开箱，Esc 暂停（暂停界面可存档）。

手机：左半屏拖动移动，右半屏拖动瞄准，屏幕按钮开火/换弹/踢腿，按钮位置可自行拖动。

手柄：Xbox / PS 标准布局，RT 开火，A 跳，B 闪避，X 换弹，Y 切枪，R3 踢腿，Start 暂停。

### 这个包里有什么

- `ZombieVillage.exe`：Windows，双击即玩，免安装（走系统自带 WebView2）。
- `ZombieVillage.apk`：安卓，零权限、完全离线，装好桌面有图标。
- `index.html`：网页版，Chrome / Edge / Safari 打开就能玩，不需要联网。
- `说明_README.txt`：上面这份说明。

一个人做的。手绘铅笔 + 水彩的美术方向，脚步声和僵尸低吼都是代码实时合成的。
有问题或者想加东西，留言就行。
```

---

## 三、上传顺序（itch 后台一共 4 步）

1. **Create new project** → Title 填 `ZOMBIE VILLAGE`（或中文名放副标题），
   Project URL 会自动生成 `xxx.itch.io/zombie-village`。
2. **Classification**：Kind of project 选 **Downloadable**；Pricing 填 `2.00` 或勾
   "$2 or donate"；Genre = Action；Tags 抄上面的 10 个。
3. **Uploads**（两个包，缺一不可）：
   - `ZombieVillage_demo_html5.zip` → 勾 **"This file will be played in the browser"**、
     再勾 **"Mobile friendly"**（就是免费试玩版，前 3 波）。
   - `ZombieVillage_v1.0.zip` → 勾 **"This file will be downloaded by players"**，
     平台勾 **Windows** 和 **Android**。这是花钱买的完整版。
   - 顺序上先传试玩包，itch 会自动把它变成页面顶部的 **"Play in browser"** 按钮，
     下载按钮排在下面。
4. **Images**：
   - Cover image → `cover_630x500.png`
   - Screenshots → 按 `01` → `06` 的顺序上传（第一张就是页面顶部大图，用荒村远景或开火那一张）
   - 想更完整的话，再传一张 `03_开火.png` 当第二屏
5. **Description** 粘英文正文；想加中文就往下再粘一段中文正文，中间用 `---` 分隔。
6. **Visibility** 先设 **Draft**，点 Save & view page 自己看一遍，满意了再改 **Public**。

---

## 四、截图说明（按顺序）

| 序号 | 文件名 | 画面内容 |
| --- | --- | --- |
| 1 | `01_荒村远景.png` | 村庄土路全景、手枪在手上，HUD 满血 |
| 2 | `02_尸群逼近.png` | 6 只不同种类僵尸从 6–12 米逼近 |
| 3 | `03_开火.png` | 霰弹枪近距离开火，僵尸中弹喷血、爆头加分提示 |
| 4 | `04_尸王降临.png` | 8 米高拼合尸王占满画面，顶部红色尸王血条 |
| 5 | `05_宝箱.png` | 地上木宝箱 + 黄色光圈 |
| 6 | `06_暂停存档.png` | 暂停面板（保存进度按钮） |
