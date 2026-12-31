# sheet.py CODE [CODE..] : sheets/CODE.jpg = [a south side | b north side low | t above] / [g one end | h other end | e along]
import json
import math
import os
import subprocess
import sys

import cap

PL = json.load(
    open(
        "D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/placements.json",
        encoding="utf8",
    )
)


def first(
    k,
):  # seconds before the first photo: long after a far move, while the sim loads the country around it
    p = [x for m in PL[k].values() for x in m][0][1:3]
    try:
        q = json.load(open("last.json"))
    except Exception:
        q = [0, 0]
    json.dump(p, open("last.json", "w"))
    d = math.hypot((p[0] - q[0]) * 111, (p[1] - q[1]) * 66)
    return "13" if d < 15 else "24" if d < 60 else "40"


from PIL import Image, ImageDraw

open("busy", "w").close()
for k in sys.argv[1:]:
    S = Image.new("RGB", (3 * 640, 2 * 400))
    wide = (
        "WIDE"
        in subprocess.run(
            [sys.executable, "v.py", k, "shape"], capture_output=True, text=True
        ).stdout
    )
    for n, v in enumerate("abtpqr" if wide else "abtghe"):
        o = subprocess.run(
            [sys.executable, "v.py", k, v, first(k) if n == 0 else "3.2"],
            capture_output=True,
            text=True,
        )
        i = cap.grab().crop((570, 30, 2870, 1467 if 0 else 1380))
        i.save(f"sheets/{k}_{v}.jpg", quality=80)
        j = i.resize((640, 376))
        ImageDraw.Draw(j).text((6, 4), v, fill=(255, 0, 0))
        S.paste(j, ((n % 3) * 640, (n // 3) * 400))
    print(o.stdout.strip() or o.stderr[-300:])
    S.save(f"sheets/{k}.jpg", quality=82)
os.remove("busy")
