# -*- coding: utf-8 -*-
"""在生成的封面插画上叠加标题，输出 itch 630x500（2 倍）"""
import os
from PIL import Image, ImageDraw, ImageFont

D = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat\steam\itch"
SRC = os.path.join(D, "_cover_art.png")
OUT = os.path.join(D, "cover_630x500.png")

W, H = 1260, 1000
bg = Image.open(SRC).convert("RGB")
s = max(W / bg.width, H / bg.height)
bg = bg.resize((int(bg.width * s + 0.5), int(bg.height * s + 0.5)), Image.LANCZOS)
x = (bg.width - W) // 2
y = int((bg.height - H) * 0.30)
canvas = bg.crop((x, y, x + W, y + H)).convert("RGBA")

# 底部压暗
grad = Image.new("RGBA", (W, 430), (0, 0, 0, 0))
d = ImageDraw.Draw(grad)
for i in range(430):
    a = int(228 * (i / 430) ** 1.35)
    d.line([(0, i), (W, i)], fill=(10, 6, 8, a))
canvas.alpha_composite(grad, (0, H - 430))

d = ImageDraw.Draw(canvas)
FONT_B = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_R = r"C:\Windows\Fonts\msyh.ttc"
FONT_L = r"C:\Windows\Fonts\impact.ttf"

def text(p, s, font, fill, anchor="la", stroke=0, sfill=(0, 0, 0, 255)):
    d.text(p, s, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)

f_kick = ImageFont.truetype(FONT_B, 32)
text((56, 40), "第一人称 · 僵尸波次生存", f_kick, (255, 218, 132, 255), stroke=2)

f_badge = ImageFont.truetype(FONT_B, 30)
label = "WIN / ANDROID / WEB"
tw = d.textlength(label, font=f_badge)
bx, by = W - 56 - tw - 40, 34
d.rounded_rectangle([bx, by, W - 56, by + 54], radius=27, fill=(0, 0, 0, 120),
                    outline=(255, 214, 120, 160), width=2)
text((bx + 20, by + 10), label, f_badge, (255, 228, 152, 255))

f_title = ImageFont.truetype(FONT_B, 156)
text((48, H - 336), "荒村尸潮", f_title, (255, 255, 255, 255), stroke=10, sfill=(84, 12, 12, 255))

f_en = ImageFont.truetype(FONT_L, 70)
text((54, H - 172), "ZOMBIE VILLAGE", f_en, (255, 226, 140, 255), stroke=4, sfill=(38, 6, 6, 255))

f_sub = ImageFont.truetype(FONT_R, 34)
text((56, H - 78), "8 米高拼合尸王 · 无限波次 · 手绘铅笔风", f_sub, (240, 234, 226, 255))

canvas.convert("RGB").save(OUT, quality=95)
print("saved", OUT, os.path.getsize(OUT))
