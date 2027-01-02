from PIL import Image
import os

base = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat"
src = os.path.join(base, "_icon", "raw.png")
im = Image.open(src).convert("RGB")
w, h = im.size

# 去掉手绘图幅的纸边：四边各切掉 7%
m = int(w * 0.07)
im = im.crop((m, m, w - m, h - m))
side = min(im.size)
left = (im.size[0] - side) // 2
top = (im.size[1] - side) // 2
im = im.crop((left, top, left + side, top + side)).resize((1024, 1024), Image.LANCZOS)

out = os.path.join(base, "_icon")
im.save(os.path.join(out, "icon-1024.png"))
im.resize((512, 512), Image.LANCZOS).save(os.path.join(out, "icon-512.png"))

# Windows 图标（多尺寸 ico）
ico_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
im.save(os.path.join(out, "zombie-village.ico"), sizes=ico_sizes)

print("ok", im.size)
