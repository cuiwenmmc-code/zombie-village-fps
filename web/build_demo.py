# -*- coding: utf-8 -*-
"""从完整版游戏生成 itch / 网页试玩版：前 3 波免费，第 4 波起弹购买闸门。

用法：python build_demo.py
输入：../zombie-garage-fps.html（完整版，勿改）
输出：index.html（试玩版，可直接丢到 itch / Cloudflare Pages）
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "zombie-garage-fps.html")
OUT = os.path.join(HERE, "index.html")

FREE_WAVES = 3
ITCH_URL = "https://cuiwenmmc.itch.io/zombie-village"

src = open(SRC, encoding="utf-8").read()

# ---------- ① 购买闸门层 ----------
PAYWALL = """
<!-- ===== 试玩版购买闸门（前 3 波免费） ===== -->
<div class="overlay hidden" id="demoOverlay">
  <div class="panel">
    <div class="kicker">FREE DEMO · 3 ROUNDS</div>
    <h1>试玩<span>到此为止</span></h1>
    <p class="desc" id="demoSub">免费试玩的 3 波已经清空了。</p>
    <p class="desc">第 4 波才是真正的荒村：尸王每 3 波压一次场，
      血量、移速一波比一波狠，六种僵尸和三种宝箱全在后面等着。</p>
    <div class="cta" id="btnBuyFull">去 itch.io 购买完整版 · $2</div>
    <p class="desc" style="margin-top:6px">完整版是一个下载包：Windows 免安装 exe ＋ 安卓 apk ＋
      完整网页版，买一次，永久离线可玩，无限波次。</p>
    <div class="cta ghost" id="btnDemoAgain">重新打前 3 波</div>
    <div class="foot" id="demoFoot">购买后下载包里的 index.html 就是无限波次版本</div>
  </div>
</div>
<div id="demoBadge">试玩版 · 前 3 波免费</div>
<style>
  #demoBadge{position:fixed;left:14px;bottom:14px;z-index:60;pointer-events:none;
    font-size:12px;letter-spacing:.08em;color:#ffe9b0;background:rgba(20,12,10,.55);
    border:1px solid rgba(255,214,120,.45);border-radius:99px;padding:5px 12px;
    font-family:inherit}
  #demoOverlay .panel{max-width:620px}
  #btnBuyFull{background:#fa4b4b;border-color:#fa4b4b}
</style>

<!-- ===== 阵亡层 ===== -->"""

anchor = "<!-- ===== 阵亡层 ===== -->"
assert anchor in src, "阵亡层锚点没找到"
src = src.replace(anchor, PAYWALL.strip("\n"), 1)

# ---------- ② 闸门逻辑 ----------
JS = """  /* ===== 试玩版闸门：前 %d 波免费，之后需购买完整版 ===== */
  var DEMO = { limit: %d, buyUrl: '%s' };
  var demoLocked = false;
  function demoGate() {
    if (demoLocked) return;
    demoLocked = true;
    wave.state = 'locked';
    wave.queue.length = 0;
    var ov = document.getElementById('demoOverlay');
    var sub = document.getElementById('demoSub');
    if (sub) sub.textContent = '免费试玩的 ' + DEMO.limit + ' 波已经清空了 · 本局击杀 ' +
      killsTotal + ' 只 · 爆头 ' + headTotal + ' 次';
    if (document.pointerLockElement) document.exitPointerLock();
    if (ov) ov.classList.remove('hidden');
  }
  (function () {
    var buy = document.getElementById('btnBuyFull');
    if (buy) buy.addEventListener('click', function (e) {
      e.stopPropagation();
      window.open(DEMO.buyUrl, '_blank');
    });
    var again = document.getElementById('btnDemoAgain');
    if (again) again.addEventListener('click', function (e) {
      e.stopPropagation();
      location.reload();
    });
    var ov = document.getElementById('demoOverlay');
    if (ov) ov.addEventListener('click', function (e) { e.stopPropagation(); });
  })();
  let killsTotal = 0, headTotal = 0;""" % (FREE_WAVES, FREE_WAVES, ITCH_URL)

anchor2 = "  let killsTotal = 0, headTotal = 0;"
assert anchor2 in src, "killsTotal 锚点没找到"
src = src.replace(anchor2, JS, 1)

# startWave 开头加闸门
old_start = """  function startWave() {
    wave.index += 1;"""
new_start = """  function startWave() {
    if (demoLocked) return;
    if (wave.index >= DEMO.limit) { demoGate(); return; }
    wave.index += 1;"""
assert old_start in src, "startWave 锚点没找到"
src = src.replace(old_start, new_start, 1)

# 波间休息结束 → 决定开下一波还是弹闸门
old_upd = """      if (wave.timer <= 0) startWave();"""
new_upd = """      if (wave.timer <= 0) {
        if (wave.index >= DEMO.limit) demoGate(); else startWave();
      }"""
assert old_upd in src, "updateWaves 锚点没找到"
src = src.replace(old_upd, new_upd, 1)

# 标题里标一下试玩
src = src.replace("<title>荒村尸潮 · 波次生存</title>", "<title>荒村尸潮 · 试玩版</title>", 1)

open(OUT, "w", encoding="utf-8", newline="\n").write(src)
print("built", OUT, len(src.encode("utf-8")), "bytes, free waves =", FREE_WAVES)
