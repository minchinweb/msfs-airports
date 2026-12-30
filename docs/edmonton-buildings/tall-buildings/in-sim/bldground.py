# ground under each listed building, from the sim (aircraft frozen, sim unpaused, paused at the end)
import csv
import json
import sys
import time

sys.path.insert(0, "..")
from ground import read
import slew

T = list(
    csv.DictReader(
        open(
            "D:/Code/msfs-airports/docs/edmonton-buildings/tall-buildings/tall-buildings.csv",
            encoding="utf-8-sig",
        )
    )
)[:50]
T.sort(key=lambda r: (round(float(r["lon"]) / 0.03), float(r["lat"])))
h = 1300 * 3.2808
R = {}
p = lambda r: (float(r["lat"]), float(r["lon"]))
slew.place(*p(T[0]), h, 0)
time.sleep(0.5)
for e in (
    "FREEZE_LATITUDE_LONGITUDE_SET",
    "FREEZE_ALTITUDE_SET",
    "FREEZE_ATTITUDE_SET",
):
    slew.ev(e, 1)
slew.ev("PAUSE_OFF")
time.sleep(4)
try:
    for r in T:
        a = read(p(r), h, 1.6)
        b = read(p(r), h, 1.1)
        if abs(a - b) > 0.05:
            a, b = b, read(p(r), h, 1.5)
        q = (p(r)[0] - 70 / 111300, p(r)[1])
        c = read(q, h, 1.3)
        R[r["rank"]] = [round(b, 2), round(c, 2), round(abs(a - b), 2)]
finally:
    slew.ev("PAUSE_ON")
    json.dump(R, open("bldground.json", "w"))
    print(len(R), R)
