# -*- coding: utf-8 -*-
"""中英文切换验收：EN 模式下扫残留中文、截图、再切回中文。"""
import os, json
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "index.html")
TEST = os.path.join(HERE, "_lang_test.html")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ARGS = ["--no-sandbox", "--disable-dev-shm-usage", "--autoplay-policy=no-user-gesture-required",
        "--hide-scrollbars", "--enable-unsafe-swiftshader", "--mute-audio"]

hook = """  let killsTotal = 0, headTotal = 0;
  window.__t = {
    get wave() { return wave; },
    setW: function (n, st, t) { wave.index = n; wave.state = st; wave.timer = (t === undefined ? 0.05 : t); },
    setKills: function (a, b) { killsTotal = a; headTotal = b; },
    openChest: function () { openChest(chests[0]); },
    feed: function (t, h) { addFeed(t, !!h); }
  };"""
src = open(SRC, encoding="utf-8").read()
assert "  let killsTotal = 0, headTotal = 0;" in src
open(TEST, "w", encoding="utf-8").write(src.replace("  let killsTotal = 0, headTotal = 0;", hook, 1))

SCAN = """() => {
  const skip = new Set(['SCRIPT','STYLE','TEXTAREA','NOSCRIPT']);
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    if (n.parentNode && skip.has(n.parentNode.nodeName)) continue;
    const t = n.nodeValue.trim();
    if (!t) continue;
    if (!/[\\u3400-\\u9fff]/.test(t)) continue;
    const el = n.parentNode;
    if (el && el.id === 'langBtn') continue;
    const cs = el ? getComputedStyle(el) : null;
    const vis = cs && cs.display !== 'none' && cs.visibility !== 'hidden' && cs.opacity !== '0';
    out.push((vis ? 'V ' : 'h ') + t.slice(0, 60));
  }
  return out;
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, executable_path=CHROME, args=ARGS)
    ctx = b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=1)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:300]))
    pg.goto("file:///" + TEST.replace("\\", "/"), wait_until="commit", timeout=20000)
    for _ in range(40):
        pg.wait_for_timeout(250)
        if pg.evaluate("document.readyState") == "complete":
            break
    pg.wait_for_timeout(900)

    print("== 中文原始态 ==")
    print("title:", pg.title())
    print("左残留:", json.dumps(pg.evaluate(SCAN), ensure_ascii=False)[:600])

    # 切到英文
    pg.eval_on_selector("#langBtn", "el => el.click()")
    pg.wait_for_timeout(500)
    print("== 切到 EN ==")
    print("title:", pg.title())
    print("按钮:", pg.eval_on_selector("#langBtn", "el => el.textContent"))
    left = pg.evaluate(SCAN)
    print("残留中文条数:", len(left))
    print(json.dumps(left, ensure_ascii=False))
    pg.screenshot(path=os.path.join(HERE, "_lang_menu_en.png"))

    # 进游戏看 HUD / 提示 / 宝箱
    pg.eval_on_selector("#startOverlay .cta", "el => el.click()")
    pg.wait_for_timeout(1800)
    pg.evaluate("() => { window.__t.setKills(7, 3); window.__t.feed('游尸 · 爆头', true); }")
    pg.wait_for_timeout(300)
    print("HUD:", pg.evaluate("() => [document.querySelector('#hpText').innerText, document.querySelector('#weaponName').innerText, document.querySelector('#topRight').innerText.replace(/\\n/g,' | ')]"))
    print("feed:", pg.evaluate("() => document.querySelector('#killfeed').innerText"))
    pg.screenshot(path=os.path.join(HERE, "_lang_hud_en.png"))

    # 触屏/开箱类动态文案
    pg.evaluate("() => { window.__t.feed('踹飞 3 只', false); window.__t.feed('尸王 倒下 · 回血 +30 · 掉落宝箱', true); }")
    pg.wait_for_timeout(250)
    print("feed2:", pg.evaluate("() => document.querySelector('#killfeed').innerText.replace(/\\n/g,' | ')"))

    # 切回中文
    pg.eval_on_selector("#langBtn", "el => el.click()")
    pg.wait_for_timeout(500)
    print("== 切回中文 ==")
    print("title:", pg.title())
    print("按钮:", pg.eval_on_selector("#langBtn", "el => el.textContent"))
    print("HUD:", pg.evaluate("() => document.querySelector('#hpText').innerText + ' || ' + document.querySelector('#weaponName').innerText"))
    pg.screenshot(path=os.path.join(HERE, "_lang_hud_zh.png"))

    print("localStorage:", pg.evaluate("() => localStorage.getItem('hv_lang')"))
    print("pageerrors:", errs[:6])
    b.close()

os.remove(TEST)
print("ok")
