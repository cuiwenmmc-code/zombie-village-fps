# -*- coding: utf-8 -*-
"""把中英文切换块插进完整版 HTML（幂等：已插过就替换旧块）。"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "zombie-garage-fps.html")
BLOCK = os.path.join(HERE, "i18n_block.html")

html = open(SRC, encoding="utf-8").read()
block = open(BLOCK, encoding="utf-8").read().strip("\n")

START = "<!-- ===== 中英文切换 / Language switch ===== -->"
END = "<!-- ===== 中英文切换 end ===== -->"

# 旧块先摘掉
if START in html:
    pat = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    html = pat.sub("", html)

payload = block + "\n" + END + "\n"
assert "</body>" in html
i = html.rindex("</body>")
html = html[:i] + payload + html[i:]

open(SRC, "w", encoding="utf-8", newline="\n").write(html)
print("patched", SRC, len(html.encode("utf-8")), "bytes")
