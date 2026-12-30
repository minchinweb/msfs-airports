# bld.py RANK.. : bld/NN.jpg = [t from above | s from the south | n from the north], with the listed footprint area (square) and height drawn on
import csv
import json
import math
import sys
import time

from PIL import Image, ImageDraw
import cap

T = {
    r["rank"]: r
    for r in csv.DictReader(
        open(
            "D:/Code/msfs-airports/docs/edmonton-buildings/tall-buildings/tall-buildings.csv",
            encoding="utf-8-sig",
        )
    )
}
G = json.load(open("bldground.json"))
F = float(json.load(open("bldf.json")))


def proj(p, c, t):  # local metres (e,n,up); pixel in the 3440x1440 window
    w = [t[i] - c[i] for i in range(3)]
    m = math.hypot(*w)
    w = [x / m for x in w]
    r = [w[1], -w[0], 0]
    m = math.hypot(*r)
    r = [x / m for x in r]
    u = [
        r[1] * w[2] - r[2] * w[1],
        r[2] * w[0] - r[0] * w[2],
        r[0] * w[1] - r[1] * w[0],
    ]
    d = [p[i] - c[i] for i in range(3)]
    z = sum(a * b for a, b in zip(d, w))
    return (
        1720 + F * sum(a * b for a, b in zip(d, r)) / z,
        720 - F * sum(a * b for a, b in zip(d, u)) / z,
    )


last = None
for k in sys.argv[1:]:
    r = T[k]
    la, lo, h, A = (float(r[x]) for x in ("lat", "lon", "height_m", "footprint_m2"))
    g = G[k][0]
    kx = 111320 * math.cos(math.radians(la))
    s = math.sqrt(A) / 2
    near = last and math.hypot((la - last[0]) * 111300, (lo - last[1]) * kx) < 1200
    last = (la, lo)
    S = Image.new("RGB", (3 * 760, 480))
    D = max(170, 1.9 * h + 60)
    for n, (v, c, t) in enumerate(
        (
            ("t", (0, -(h + 260) * 0.05, h + 260), (0, 0, h)),
            ("s", (D * 0.25, -D, h * 0.75 + D * 0.42), (0, 0, h * 0.45)),
            ("n", (-D * 0.25, D, h * 0.75 + D * 0.42), (0, 0, h * 0.45)),
        )
    ):
        f = lambda q: (la + q[1] / 111300, lo + q[0] / kx)
        a, b = f(c), f(t)
        open("cmd.txt", "w").write(
            f"{k}{v}{time.time():.0f} {a[0]:.7f} {a[1]:.7f} {g+c[2]:.1f} {b[0]:.7f} {b[1]:.7f} {g+t[2]:.1f} 0.8 {la-900/111300:.6f} {lo:.6f} {g+900:.0f}"
        )
        time.sleep((11 if not near else 7) if n == 0 else 4.5)
        im = cap.grab()
        im.crop((570, 30, 2870, 1420)).save(f"bld/{int(k):02d}_{v}.jpg", quality=82)
        d = ImageDraw.Draw(im)
        P = lambda z: [
            proj((x, y, z), c, t) for x, y in ((-s, -s), (s, -s), (s, s), (-s, s))
        ]
        lo_, hi = P(0), P(h)
        for q, col in ((lo_, (255, 230, 0)), (hi, (255, 0, 0))):
            d.line(q + q[:1], fill=col, width=4)
        for x, y in zip(lo_, hi):
            d.line([x, y], fill=(255, 120, 0), width=3)
        j = im.crop((570, 30, 2870, 1420)).resize((756, 457))
        ImageDraw.Draw(j).text(
            (6, 4),
            f"{k} {r['name'] or r['address'] or r['osm_id']} {h:.0f}m {v}",
            fill=(255, 0, 0),
        )
        S.paste(j, (760 * n, 0))
    S.save(f"bld/{int(k):02d}.jpg", quality=85)
    print(k, r["name"], open("ack.txt").read(), flush=True)
