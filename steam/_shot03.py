# -*- coding: utf-8 -*-
"""单独重拍 03 开火：霰弹枪，抓枪体可见 + 血花的一帧"""
import os
import importlib.util
from playwright.sync_api import sync_playwright

STEAM = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\steam"
OUT = os.path.join(STEAM, "shots")
DBG = os.path.join(STEAM, "_dbg.html")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ARGS = ["--no-sandbox", "--disable-dev-shm-usage", "--autoplay-policy=no-user-gesture-required",
        "--hide-scrollbars", "--enable-unsafe-swiftshader", "--mute-audio"]

with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, executable_path=CHROME, args=ARGS)
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:160]))
    pg.goto("file:///" + DBG.replace("\\", "/"), wait_until="commit", timeout=20000)
    for _ in range(40):
        pg.wait_for_timeout(250)
        if pg.evaluate("document.readyState") == "complete":
            break
    pg.wait_for_timeout(900)
    pg.eval_on_selector("#startOverlay .cta", "el => el.click()")
    pg.wait_for_timeout(900)
    pg.evaluate("""() => { const D = window.__dbg; D.hold(); D.kills(29);
      D.place('walker', 7.0, -1.1); D.place('walker', 8.5, 1.5); D.place('brute', 12.0, -0.4); }""")
    pg.keyboard.press("3")
    pg.wait_for_timeout(180)
    pg.mouse.move(960, 500)
    pg.mouse.down()
    for i, ms in enumerate([0, 60, 120, 200, 300]):
        if ms:
            pg.wait_for_timeout(ms)
        pg.screenshot(path=os.path.join(OUT, "_g%d.png" % i))
    pg.mouse.up()
    print("errs", errs[:4])
    b.close()
print("ok")
