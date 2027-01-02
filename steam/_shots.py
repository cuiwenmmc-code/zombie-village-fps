import os
from playwright.sync_api import sync_playwright

SRC = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\zombie-garage-fps.html"
DBG = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\steam\_dbg.html"
OUT = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\steam\shots"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

src = open(SRC, encoding="utf-8").read()
anchor = "  let killsTotal = 0, headTotal = 0;"
assert anchor in src, "anchor not found"
hook = """  window.__dbg = {
    wave: wave, player: player, camera: camera, groundH: groundH, makeChest: makeChest,
    getZ: function () { return zombies; },
    hold: function () {
      wave.queue.length = 0; wave.state = 'idle'; wave.timer = 99999; wave.spawnTimer = 99999;
      wave.total = 0; wave.spawned = 0; wave.killed = 0;
      for (var i = 0; i < zombies.length; i++) {
        var g = zombies[i].group;
        if (g && g.parent) g.parent.remove(g);
      }
      zombies.length = 0;
      player.hp = 100; player.maxHp = 100; player.shake = 0;
    },
    fwd: function () { var v = new THREE.Vector3(); camera.getWorldDirection(v); return v; },
    right: function () { var v = this.fwd(); return new THREE.Vector3(-v.z, 0, v.x); },
    place: function (type, dist, side) {
      var p = player.pos, f = this.fwd(), r = this.right();
      var x = p.x + f.x * dist + r.x * (side || 0);
      var z = p.z + f.z * dist + r.z * (side || 0);
      var zb = makeZombie(type);
      zb.pos.set(x, groundH(x, z), z);
      zb.group.position.copy(zb.pos);
      zb.state = 'active';
      zb.group.lookAt(p.x, zb.group.position.y, p.z);
      zombies.push(zb);
      return zombies.length;
    },
    pause: function () { togglePause(); },
    kills: function (n) { killsTotal = n; headTotal = Math.floor(n / 3); },
    placeChest: function (dist, kind) {
      var p = player.pos, f = this.fwd();
      makeChest(p.x + f.x * dist, p.z + f.z * dist, kind || null);
      return chests.length;
    }
  };
"""
open(DBG, "w", encoding="utf-8").write(src.replace(anchor, hook + anchor, 1))
os.makedirs(OUT, exist_ok=True)

ARGS = ["--no-sandbox", "--disable-dev-shm-usage", "--autoplay-policy=no-user-gesture-required",
        "--hide-scrollbars", "--enable-unsafe-swiftshader", "--mute-audio"]


def new_page(b, errs):
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.goto("file:///" + DBG.replace("\\", "/"), wait_until="commit", timeout=20000)
    for _ in range(40):
        pg.wait_for_timeout(250)
        if pg.evaluate("document.readyState") == "complete":
            break
    pg.wait_for_timeout(900)
    pg.eval_on_selector("#startOverlay .cta", "el => el.click()")
    pg.wait_for_timeout(900)
    return ctx, pg


with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, executable_path=CHROME, args=ARGS)
    errs = []

    # ① 荒村远景
    ctx, pg = new_page(b, errs)
    pg.evaluate("() => window.__dbg.hold()")
    pg.wait_for_timeout(500)
    pg.screenshot(path=OUT + r"\01_荒村远景.png")
    print("1 ok, hp", pg.evaluate("() => window.__dbg.player.hp"))
    ctx.close()

    # ② 尸群逼近
    ctx, pg = new_page(b, errs)
    pg.evaluate("""() => { const D = window.__dbg; D.hold(); D.kills(37);
      D.place('walker', 6.5, -1.6); D.place('walker', 8.2, 1.4); D.place('runner', 9.6, -2.8);
      D.place('crawler', 8.8, 3.4); D.place('brute', 11.5, 0.3); D.place('screamer', 10.5, 2.2); }""")
    pg.wait_for_timeout(140)
    pg.screenshot(path=OUT + r"\02_尸群逼近.png")
    print("2 ok")
    ctx.close()

    # ③ 开火：霰弹枪近距离爆头瞬间
    ctx, pg = new_page(b, errs)
    pg.evaluate("""() => { const D = window.__dbg; D.hold(); D.kills(24);
      D.place('walker', 6.2, -0.5); D.place('walker', 7.4, 0.9); D.place('brute', 10.5, -0.1); }""")
    pg.keyboard.press("3")
    pg.wait_for_timeout(160)
    pg.mouse.move(960, 520)
    pg.mouse.down()
    for i in range(6):
        pg.screenshot(path=OUT + r"\_fire%d.png" % i)
        pg.wait_for_timeout(33)
    pg.mouse.up()
    print("3 ok")
    ctx.close()

    # ④ 尸王：18 米，卡满画面
    ctx, pg = new_page(b, errs)
    pg.evaluate("""() => { const D = window.__dbg; D.hold(); D.place('boss', 18, 0); }""")
    pg.wait_for_timeout(160)
    pg.screenshot(path=OUT + r"\04_尸王降临.png")
    print("4 ok, hp", pg.evaluate("() => window.__dbg.player.hp"))
    ctx.close()

    # ⑤ 宝箱
    ctx, pg = new_page(b, errs)
    pg.evaluate("""() => { const D = window.__dbg; D.hold(); D.placeChest(3.2, null); }""")
    pg.wait_for_timeout(220)
    pg.screenshot(path=OUT + r"\05_宝箱.png")
    print("5 ok")
    ctx.close()

    # ⑥ 暂停菜单
    ctx, pg = new_page(b, errs)
    pg.evaluate("() => { const D = window.__dbg; D.hold(); D.kills(41); }")
    pg.wait_for_timeout(300)
    pg.evaluate("() => window.__dbg.pause()")
    pg.wait_for_timeout(600)
    pg.screenshot(path=OUT + r"\06_暂停存档.png")
    print("6 ok")
    ctx.close()

    print("pageerrors:", errs[:6])
    b.close()
print("done")
