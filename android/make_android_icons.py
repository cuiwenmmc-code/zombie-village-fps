from PIL import Image, ImageDraw
import os

base = r"C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat"
res = os.path.join(base, "android", "res")
src = Image.open(os.path.join(base, "icon", "game-icon-1024.png")).convert("RGB")

# 传统图标（< 8.0）
for d, size in [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]:
    outdir = os.path.join(res, "mipmap-" + d)
    os.makedirs(outdir, exist_ok=True)
    src.resize((size, size), Image.LANCZOS).save(os.path.join(outdir, "ic_launcher.png"))

# 自适应图标前景（8.0+）：留安全边距，透明底
fg = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
inner = int(432 * 0.72)
face = src.resize((inner, inner), Image.LANCZOS).convert("RGBA")
mask = Image.new("L", (inner, inner), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, inner - 1, inner - 1], radius=int(inner * 0.22), fill=255)
fg.paste(face, ((432 - inner) // 2, (432 - inner) // 2), mask)
os.makedirs(os.path.join(res, "drawable-nodpi"), exist_ok=True)
fg.save(os.path.join(res, "drawable-nodpi", "ic_launcher_foreground.png"))
print("icons ok")
