"""Measure the sim's own ground along the drawn roads: ground.py PLAN.json OUT.json

PLAN: {site: {datum, lat, lon, roads: {road: [[station, road level above datum, [lat, lon], ...], ...]}}}.  OUT: {site: {road: [[station,
ground above datum], ...]}}, saved after every site, so a run can be stopped and started again.  The height only updates while the sim
runs: the aircraft is frozen in place, the sim unpaused, and paused again at the end.  A reading needs 0.25 s after each move; faster
gives the ground of an earlier point.  A file named `stop` ends it (don't kill it: the sim would stay unpaused).  It also ends when
somebody else moves the aircraft.  Checked 2026-12-28: readings repeat, and road edges are at most 0.22 m above the centre.
"""

import json
import os
import sys
import time

import slew

STEP = 24.0


def read(p, h, w):
    slew.place(p[0], p[1], h, 0)
    time.sleep(w)
    r = slew.read()
    if not r:
        raise SystemExit("no answer from the sim")
    if (
        abs(r["PLANE LATITUDE"] - p[0]) > 1e-4
        or abs(r["PLANE LONGITUDE"] - p[1]) > 1e-4
    ):
        raise SystemExit("somebody else moved the aircraft")
    return r["GROUND ALTITUDE"]


def main(plan, out):
    P = json.load(open(plan))
    R = json.load(open(out)) if os.path.exists(out) else {}
    todo = sorted(
        (c for c in P if c not in R), key=lambda c: (round(P[c]["lat"], 1), P[c]["lon"])
    )
    t0, first, n, again = time.time(), True, 0, 0
    try:
        for k, c in enumerate(todo):
            S = P[c]
            d = S["datum"]
            h = (d + 90) * 3.2808
            res = {}
            pts = []
            for road, rows in S["roads"].items():
                last = -1e9
                for i, r in enumerate(rows):
                    if r[0] - last >= STEP - 0.5 or i == len(rows) - 1 or r[0] < last:
                        pts.append((road, r))
                        last = r[0]
            if not pts:
                R[c] = {}
                continue
            slew.place(*pts[0][1][2], h, 0)
            if first:
                time.sleep(0.5)
                for e in (
                    "FREEZE_LATITUDE_LONGITUDE_SET",
                    "FREEZE_ALTITUDE_SET",
                    "FREEZE_ATTITUDE_SET",
                ):
                    slew.ev(e, 1)
                slew.ev("PAUSE_OFF")
                first = False
            t = hold = time.time()
            v0 = None
            while (
                time.time() - t < 12 and time.time() - hold < 2.5
            ):  # terrain loads: wait until the first point holds
                v = read(pts[0][1][2], h, 0.1)
                if v != v0:
                    v0, hold = v, time.time()
            for road, r in pts:
                v = read(r[2], h, 0.25)
                n += 1
                if abs(v - d - r[1]) > 0.6:  # odd: read again until two agree
                    for _ in range(4):
                        u = read(r[2], h, 0.4)
                        again += 1
                        if abs(u - v) < 0.05:
                            break
                        v = u
                res.setdefault(road, []).append([r[0], round(v - d, 2)])
            R[c] = res
            json.dump(R, open(out + ".tmp", "w"))
            os.replace(out + ".tmp", out)
            print(
                f"{k+1}/{len(todo)} {c} {len(pts)} points, {n} total, {again} re-read, {round(time.time()-t0)} s",
                flush=True,
            )
            if os.path.exists("stop"):
                print("stopped by file")
                break
    finally:
        slew.place(53.5633, -113.32, 1560 * 3.2808, 0)
        slew.ev("PAUSE_ON")
        time.sleep(0.3)
        print("sim paused again", flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:3])
