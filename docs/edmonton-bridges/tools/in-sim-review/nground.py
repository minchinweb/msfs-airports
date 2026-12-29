# nground.py PLAN OUT site... : sim ground at every point of PLAN; two readings that agree
import json
import os
import sys
import time

from ground import read
import slew

P = json.load(open(sys.argv[1]))
out = sys.argv[2]
R = json.load(open(out)) if os.path.exists(out) else {}
W = float(os.environ.get("W", "1.25"))
todo = [
    c
    for c in (
        sys.argv[3:] or sorted(P, key=lambda c: (round(P[c]["lat"], 1), P[c]["lon"]))
    )
    if c not in R
]
h = 1300 * 3.2808
t0 = time.time()
first = True
try:
    for k, c in enumerate(todo):
        pts = [
            (i, j, r)
            for i, s in enumerate(P[c]["segs"])
            for j, r in enumerate(s["rows"])
        ]
        slew.place(*pts[0][2][4], h, 0)
        if first:
            time.sleep(0.5)
            [
                slew.ev(e, 1)
                for e in (
                    "FREEZE_LATITUDE_LONGITUDE_SET",
                    "FREEZE_ALTITUDE_SET",
                    "FREEZE_ATTITUDE_SET",
                )
            ]
            slew.ev("PAUSE_OFF")
            first = False
        time.sleep(
            float(os.environ.get("SETTLE", "25"))
        )  # far jumps: the coarse ground reads steady long before the fine one loads (up to 25 m off)
        v0 = []
        for _ in range(12):
            v0.append(read(pts[0][2][4], h, 1.25))
            if len(v0) > 3 and max(v0[-4:]) - min(v0[-4:]) < 0.03:
                break
        g = {}
        for i, j, r in pts:
            g.setdefault(str(i), []).append(round(read(r[4], h, W), 2))
        R[c] = g
        json.dump(R, open(out + ".tmp", "w"))
        os.replace(out + ".tmp", out)
        print(k + 1, len(todo), c, len(pts), round(time.time() - t0), "s", flush=True)
        if os.path.exists("gstop"):
            break
finally:
    slew.place(53.5633, -113.32, 1560 * 3.2808, 0)
    slew.ev("PAUSE_ON")
    time.sleep(0.3)
    print("paused", flush=True)
