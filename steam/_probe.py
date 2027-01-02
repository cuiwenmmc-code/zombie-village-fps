import json
from playwright.sync_api import sync_playwright

HTML = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\zombie-garage-fps.html"
OUT = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\steam"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

ARGS = [
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--autoplay-policy=no-user-gesture-required",
    "--hide-scrollbars",
    "--enable-unsafe-swiftshader",
]

with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, executable_path=CHROME, args=ARGS)
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    pg = ctx.new_page()
    errs, cerrs = [], []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.on("console", lambda m: cerrs.append(m.text[:200]) if m.type == "error" else None)
    try:
        pg.goto("file:///" + HTML.replace("\\", "/"), wait_until="commit", timeout=20000)
    except Exception as e:
        print("goto:", str(e)[:160])
    for i in range(24):
        pg.wait_for_timeout(500)
        try:
            rs = pg.evaluate("document.readyState")
        except Exception as e:
            rs = "evalfail:" + str(e)[:60]
        if i % 5 == 0:
            print(i, rs)
        if rs == "complete":
            break
    try:
        print("webgl:", pg.evaluate("() => { const c=document.createElement('canvas'); const g=c.getContext('webgl2')||c.getContext('webgl'); return g ? g.getParameter(g.VERSION) : 'NO WEBGL'; }"))
    except Exception as e:
        print("webgl fail:", str(e)[:120])
    pg.screenshot(path=OUT + r"\_probe_menu.png")
    print("errors:", errs[:5])
    print("console:", cerrs[:5])
    b.close()
