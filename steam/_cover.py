# -*- coding: utf-8 -*-
"""合成 itch.io / Steam 封面图（630x500 的 2 倍 = 1260x1000）"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat"
SHOT = os.path.join(ROOT, r"steam\shots\04_尸王降临.png")
OUT = os.path.join(ROOT, r"steam\itch\cover_630x500.png")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

W, H = 1260, 1000
FONT_B = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_R = r"C:\Windows\Fonts\msyh.ttc"
FONT_L = r"C:\Windows\Fonts\impact.ttf"

bg = Image.open(SHOT).convert("RGB")
# 等比铺满并居中裁切
s = max(W / bg.width, H / bg.height)
bg = bg.resize((int(bg.width * s + 0.5), int(bg.height * s + 0.5)), Image.LANCZOS)
x = (bg.width - W) // 2
y = int((bg.height - H) * 0.42)
bg = bg.crop((x, y, x + W, y + H))

canvas = bg.convert("RGBA")

# 上下压暗，让标题和底栏文字可读
grad_top = Image.new("RGBA", (W, 320), (0, 0, 0, 0))
d = ImageDraw.Draw(grad_top)
for i in range(320):
    a = int(150 * (1 - i / 320) ** 1.6)
    d.line([(0, i), (W, i)], fill=(8, 6, 10, a))
canvas.alpha_composite(grad_top)

grad_bot = Image.new("RGBA", (W, 330), (0, 0, 0, 0))
d = ImageDraw.Draw(grad_bot)
for i in range(330):
    a = int(215 * (i / 330) ** 1.25)
    d.line([(0, i), (W, i)], fill=(8, 5, 8, a))
canvas.alpha_composite(grad_bot, (0, H - 330))

d = ImageDraw.Draw(canvas)

def text(x, y, s, font, fill, anchor="la", stroke=0, stroke_fill=(0, 0, 0, 255)):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor,
           stroke_width=stroke, stroke_fill=stroke_fill)

# 顶部小标
f_small = ImageFont.truetype(FONT_B, 30)
text(56, 44, "第一人称 · 僵尸波次生存", f_small, (255, 214, 120, 255), stroke=2)

# 主标题
f_title = ImageFont.truetype(FONT_B, 148)
f_title2 = ImageFont.truetype(FONT_B, 148)
title = "荒村尸潮"
text(52, H - 300, title, f_title, (255, 255, 255, 255), stroke=9, stroke_fill=(72, 10, 10, 255))

# 英文副标（Impact 更硬）
f_en = ImageFont.truetype(FONT_L, 66)
text(56, H - 148, "ZOMBIE VILLAGE", f_en, (255, 226, 140, 255), stroke=4, stroke_fill=(40, 8, 8, 255))

f_sub = ImageFont.truetype(FONT_R, 34)
text(56, H - 62, "8 米高尸王 · 无限波次 · 手绘铅笔风", f_sub, (238, 232, 224, 255))

# 右上角价格/平台角标
f_badge = ImageFont.truetype(FONT_B, 30)
label = "WIN / ANDROID / WEB"
tw = d.textlength(label, font=f_badge)
bx, by = W - 56 - tw - 40, 40
d.rounded_rectangle([bx, by, W - 56, by + 54], radius=27, fill=(0, 0, 0, 130), outline=(255, 214, 120, 170), width=2)
text(bx + 20, by + 10, label, f_badge, (255, 226, 150, 255))

canvas.convert("RGB").save(OUT, quality=95)
print("saved", OUT, os.path.getsize(OUT))
