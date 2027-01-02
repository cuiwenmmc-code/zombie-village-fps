# -*- coding: utf-8 -*-
"""把两个 itch 包重建：网页版 index.html 换成最新构建（含中英文切换）。"""
import os, zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
FULL = os.path.join(ROOT, "zombie-garage-fps.html")
DEMO = os.path.join(ROOT, "web", "index.html")
README = os.path.join(ROOT, "steam", "itch", "说明.txt")
ZIP_PAID = os.path.join(ROOT, "steam", "itch", "ZombieVillage_v1.0.zip")
ZIP_DEMO = os.path.join(ROOT, "steam", "itch", "ZombieVillage_demo_html5.zip")

DT = (2027, 1, 2, 12, 0, 0)


def rebuild(zip_path, index_path, extra=None):
    tmp = zip_path + ".new"
    extra = extra or {}
    old = zipfile.ZipFile(zip_path, "r")
    names = [i.filename for i in old.infolist()]
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        for n in names:
            data = old.read(n)
            if n == "index.html":
                data = open(index_path, "rb").read()
            elif n == "说明_README.txt":
                data = open(README, "rb").read()
            elif n in extra:
                data = open(extra[n], "rb").read()
                print("  refresh", n, len(data), "bytes")
            zi = zipfile.ZipInfo(n, DT)
            zi.compress_type = zipfile.ZIP_DEFLATED
            out.writestr(zi, data)
    old.close()
    os.replace(tmp, zip_path)
    print(os.path.basename(zip_path), os.path.getsize(zip_path), "bytes", names)


rebuild(ZIP_PAID, FULL, {
    "ZombieVillage.exe": os.path.join(ROOT, "pc", "ZombieVillage.exe"),
    "ZombieVillage.apk": os.path.join(ROOT, "android", "ZombieVillage.apk"),
})
rebuild(ZIP_DEMO, DEMO)
