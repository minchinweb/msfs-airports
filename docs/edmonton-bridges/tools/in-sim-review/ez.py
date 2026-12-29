import os

from PIL import Image, ImageDraw

K = [k for l in open("pgl.txt") for k in l.split()[1:]]
S = Image.new("RGB", (1880, 1100))
for i, k in enumerate(K):
    f = f"sheets/{k}_e.jpg"
    if not os.path.exists(f):
        continue
    a = Image.open(f)
    W, H = a.size
    c = a.crop((int(W * 0.2), int(H * 0.45), int(W * 0.8), H)).resize((470, 360))
    ImageDraw.Draw(c).text((6, 6), k, fill=(255, 0, 0), font_size=24)
    S.paste(c, (470 * (i % 4), 365 * (i // 4)))
S.save("ez.jpg", quality=85)
