import json, time, base64, subprocess, os, sys, urllib.request
import websocket

EXE = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\pc\ZombieVillage.exe"
OUT = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\PC版_运行截图.png"

env = dict(os.environ)
env["HUANGCUN_PC_DEBUG"] = "1"
proc = subprocess.Popen([EXE], env=env)

def targets():
    with urllib.request.urlopen("http://127.0.0.1:9222/json/list", timeout=3) as r:
        return json.loads(r.read().decode("utf-8"))

info = None
for _ in range(40):
    time.sleep(1)
    try:
        for t in targets():
            if t.get("type") == "page" and "game.local" in t.get("url", ""):
                info = t
                break
    except Exception:
        pass
    if info:
        break

if not info:
    print("NO_TARGET")
    proc.kill()
    sys.exit(1)

print("URL:", info["url"])
print("TITLE:", info["title"])

ws = websocket.create_connection(info["webSocketDebuggerUrl"], timeout=15)
mid = [0]

def call(method, params=None):
    mid[0] += 1
    ws.send(json.dumps({"id": mid[0], "method": method, "params": params or {}}))
    while True:
        msg = json.loads(ws.recv())
        if msg.get("id") == mid[0]:
            return msg

call("Page.enable")
call("Runtime.enable")
time.sleep(2)

expr = """(function(){
  var c = document.querySelector('canvas');
  var gl = null;
  try { gl = c && (c.getContext('webgl2') || c.getContext('webgl')); } catch(e){}
  return JSON.stringify({
    canvas: !!c,
    w: c ? c.width : 0,
    h: c ? c.height : 0,
    webgl: !!gl,
    overlay: !!document.getElementById('startOverlay'),
    startBtn: !!document.querySelector('#startOverlay .cta'),
    title: document.title,
    three: typeof THREE !== 'undefined',
    ls: (function(){ try { localStorage.setItem('__t','1'); localStorage.removeItem('__t'); return true; } catch(e){ return String(e); } })()
  });
})()"""

r = call("Runtime.evaluate", {"expression": expr, "returnByValue": True})
print("EVAL:", r["result"]["result"].get("value"))

shot = call("Page.captureScreenshot", {"format": "png", "fromSurface": True})
data = shot["result"]["data"]
with open(OUT, "wb") as f:
    f.write(base64.b64decode(data))
print("SAVED:", OUT, len(data))

ws.close()
proc.kill()
print("DONE")
