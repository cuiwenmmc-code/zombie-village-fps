from playwright.sync_api import sync_playwright
p = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\steam\itch\页面预览.html"
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                           args=["--no-sandbox","--hide-scrollbars","--allow-file-access-from-files"])
    ctx = b.new_context(viewport={"width":1400,"height":1000}, device_scale_factor=1)
    pg = ctx.new_page()
    pg.goto("file:///" + p.replace("\\","/"), wait_until="load")
    pg.wait_for_timeout(1200)
    pg.screenshot(path=r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\steam\_preview_top.png")
    pg.screenshot(path=r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\steam\_preview_full.png", full_page=True)
    b.close()
print("ok")
