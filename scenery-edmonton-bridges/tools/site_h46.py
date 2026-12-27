"""H46 Henday / 66 Street (2011): Alberta 85095-1, one steel structure for both carriageways and the west path over the Henday and two ramps.

Sourced (docs/edmonton-bridges/reference/H46-henday-66-street NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, lamps.
Assumed (flagged): the structure drawn as three decks side by side, the bend in the median drawn straight, weathering steel, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import json
import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H46", "Henday / 66 Street"
DATUM = 678.00
F = "H46-henday-66-street"
LAT0, LON0 = 53.6464, -113.439
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h46-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h46_henday_66_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "sb": dict(
        ways=[57846670, 755012832, 196562910, 57846732, 1379235671, 162878654],
        far=MAIN_W,
        inner=True,
    ),
    "nb": dict(
        ways=[57846772, 473583870, 57846769, 57846666, 138837058, 255489711],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(ways=[1195950396, 1195950397, 1195950398], far=3.0, app=(60.0, 60.0)),
}
YH = {"henday": [1281085887, 1289053416], "ramps": [57846847, 57846949]}
RAIL = []
BASE = dict(
    ab="85095-1",
    gsw="RUST",
    spans=(62.0, 62.0),
    dmax=2.9,
    clr=5.4,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="S", chain="sb", way=57846732, skew=-0.12, a0=7.3, wd=21.0, t=(-15.21, 5.79), t1=(-11.59, 8.39), carriage=20.4, n=8, cols=[-13.2, -7.5, -1.9, 3.8], bare=(-1, 1)),
    dict(BASE, name="N", chain="nb", way=57846769, twin="S", wd=18.3, t=(-11.62, 2.75), t1=(-9.83, 8.49), carriage=13.8, n=7, cols=[-9.6, -6.2, -2.7, 0.8], bare=(1,)),
    dict(BASE, name="PATH", chain="path", way=1195950397, twin="S", wd=3.0, t=(-2.4, 0.63), wap=3.0, carriage=2.4, n=2, cols=[-0.9], inner=0, bare=(-1,)),
]  # fmt: skip
MARKS = {
    "N": dict(
        dash=[0.75, -2.77, -6.12],
        solid=[-9.47],
        strips=[(2.34, 2.75, 0.18)],
        lamps=[(129.6, -1), (100.6, -1), (70.6, -1), (40.1, -1), (10.1, -1)],
    ),
    "S": dict(
        dash=[2.94, -0.75], solid=[-5.26, -7.62, -13.25], strips=[(5.29, 5.79, 0.18)]
    ),
    "PATH": dict(
        strips=[(-2.35, -1.95, 0.85), (-1.95, 0.42, 0.05)],
        lamps=[(9.5, 1), (38.5, 1), (68.5, 1), (98.5, 1), (128.5, 1)],
    ),
}


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)
    # OSM draws the path along its railing, so the path deck's first returns are read again down the middle of the walk
    # (the median of nine readings, 1 m apart)
    from statistics import median

    from lidar_pil import Grid

    fr = interchange.Frame(LAT0, LON0)
    dsm = Grid(
        interchange.ROOT
        / "docs/edmonton-bridges/reference"
        / F
        / "elevation/dsm-2018-1m.tif"
    )
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
    ax = interchange._roads(THIS, fr)["path"]["ax"]
    rec = smp["path"]
    for i, s in enumerate(rec["ss"]):
        v = [
            z
            for z in (
                dsm.at(*fr.ll(*ax.en(min(ax.L, max(0.0, s + q)), -0.9)))
                for q in range(-4, 5)
            )
            if z == z
        ]
        rec["dsm"][i] = round(median(v) - DATUM, 3) if v else None
    SAMPLES.write_text(json.dumps(smp), encoding="utf-8")


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
