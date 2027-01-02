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

# 自适应图标前景（8.0+）：整幅画面铺满，交给启动器遮罩裁剪
zoom = int(432 * 1.12)
fx0 = (src.width - int(src.width / 1.12)) // 2
art = src.crop((fx0, fx0, src.width - fx0, src.height - fx0)).resize((zoom, zoom), Image.LANCZOS).convert("RGBA")
fg = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
off = (432 - zoom) // 2
fg.paste(art, (off, off))
os.makedirs(os.path.join(res, "drawable-nodpi"), exist_ok=True)
fg.save(os.path.join(res, "drawable-nodpi", "ic_launcher_foreground.png"))
print("icons ok")
