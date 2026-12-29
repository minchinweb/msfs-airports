# page.py OUT CODE ... : 6 sites a page, two rows each
import sys

from PIL import Image, ImageDraw

S = Image.new("RGB", (1960, 3 * 620))
for i, k in enumerate(sys.argv[2:8]):
    im = Image.open(f"sheets/{k}.jpg")
    x, y = 980 * (i % 2), 620 * (i // 2)
    S.paste(im.resize((972, 608)), (x, y))
    d = ImageDraw.Draw(S)
    d.rectangle((x + 300, y, x + 370, y + 16), fill="white")
    d.text((x + 304, y + 2), k.upper(), fill=(200, 0, 0))
S.save(sys.argv[1], quality=86)
