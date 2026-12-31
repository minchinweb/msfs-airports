import sys
import traceback

sys.path.insert(0, "D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges")
from PIL import Image
from bridgelib import preview
import plainbridge as p

a, b = int(sys.argv[1]), int(sys.argv[2])
C = [
    c
    for c, r in p.DATA.items()
    if r["region"] == __import__("json").load(open("region.json"))
]
for c in C[a:b]:
    try:
        r = p.build(c)
        m = r["parts"][0][1]
        for t, az, el in (
            ("a", r["views"][0][1], 14),
            ("b", r["views"][0][1] + 35, 60),
        ):
            q = dict(r["preview"])
            preview(m, f"pv/{c}{t}.png", az=az, el=el, width=720, height=330, **q)
        print(c, len(m.pos))
    except Exception:
        print(c, "FAIL", traceback.format_exc().splitlines()[-3:])
