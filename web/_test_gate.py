# -*- coding: utf-8 -*-
"""功能验证：试玩版闸门（第 4 波被拦住 + 购买层自动弹出）"""
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "index.html")
TEST = os.path.join(HERE, "_gate_test.html")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ARGS = ["--no-sandbox", "--disable-dev-shm-usage", "--autoplay-policy=no-user-gesture-required",
        "--hide-scrollbars", "--enable-unsafe-swiftshader", "--mute-audio"]

src = open(SRC, encoding="utf-8").read()
hook = """  let killsTotal = 0, headTotal = 0;
  window.__t = {
    get wave() { return wave; },
    startWave: function () { startWave(); },
    gate: function () { demoGate(); },
    setW: function (n, st, t) { wave.index = n; wave.state = st; wave.timer = (t === undefined ? 0.05 : t); },
    setKills: function (a, b) { killsTotal = a; headTotal = b; }
  };"""
assert hook.split("\n")[0] in src
open(TEST, "w", encoding="utf-8").write(src.replace("  let killsTotal = 0, headTotal = 0;", hook, 1))

with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, executable_path=CHROME, args=ARGS)
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=1)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.goto("file:///" + TEST.replace("\\", "/"), wait_until="commit", timeout=20000)
    for _ in range(40):
        pg.wait_for_timeout(250)
        if pg.evaluate("document.readyState") == "complete":
            break
    pg.wait_for_timeout(800)
    pg.eval_on_selector("#startOverlay .cta", "el => el.click()")
    pg.wait_for_timeout(1600)

    print("① 开局波次:", pg.evaluate("() => window.__t.wave.index"))
    print("② 第 1 波进行中:", pg.evaluate("() => window.__t.wave.state"))
    print("③ 购买层隐藏:", pg.eval_on_selector("#demoOverlay", "el => el.classList.contains('hidden')"))

    # 模拟打完第 3 波、休息结束
    pg.evaluate("""() => { window.__t.setKills(96, 31); window.__t.setW(3, 'intermission', 0.05); }""")
    pg.wait_for_timeout(900)
    print("④ 波次停在:", pg.evaluate("() => window.__t.wave.index"), "(应为 3)")
    print("⑤ 状态:", pg.evaluate("() => window.__t.wave.state"), "(应为 locked)")
    print("⑥ 购买层可见:", pg.eval_on_selector("#demoOverlay", "el => !el.classList.contains('hidden')"))
    print("⑦ 提示文案:", pg.eval_on_selector("#demoSub", "el => el.textContent"))

    # 再试着强开下一波
    pg.evaluate("() => window.__t.startWave()")
    pg.wait_for_timeout(400)
    print("⑧ 强开第 4 波后波次仍为:", pg.evaluate("() => window.__t.wave.index"), "(应仍为 3)")

    pg.screenshot(path=os.path.join(HERE, "_gate_paywall.png"))
    print("pageerrors:", errs[:5])
    b.close()

os.remove(TEST)
print("ok")
