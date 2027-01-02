# -*- coding: utf-8 -*-
"""不重编译地更新未签名 ipa：把 Payload/ZombieVillage.app/index.html 换成最新完整版。

App 本体是 WKWebView 壳，网页就是包里的 index.html；未签名包没有 _CodeSignature，
换资源不影响签名（Sideloadly / AltStore 重签时会整体重签）。
"""
import os, shutil, zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
IPA = os.path.join(ROOT, "ipa", "ZombieVillage-unsigned.ipa")
HTML = os.path.join(ROOT, "zombie-garage-fps.html")
TARGET = "Payload/ZombieVillage.app/index.html"
DT = (2027, 1, 2, 12, 0, 0)

tmp = IPA + ".new"
src = zipfile.ZipFile(IPA, "r")
data = open(HTML, "rb").read()
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
    for info in src.infolist():
        body = src.read(info.filename)
        if info.filename == TARGET:
            body = data
            print("refresh", TARGET, len(body), "bytes")
        zi = zipfile.ZipInfo(info.filename, DT)
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.external_attr = info.external_attr
        out.writestr(zi, body)
src.close()
shutil.move(tmp, IPA)
print(os.path.basename(IPA), os.path.getsize(IPA), "bytes")
