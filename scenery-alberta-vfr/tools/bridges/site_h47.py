"""H47 Henday / Manning Drive (2011, SE ramp 2016): Alberta 85097-1 to -7, the two Manning Drive decks and the EN ramp over the Henday, and
the SE and EN ramps over the Henday, Manning Drive and each other.

Sourced (docs/edmonton-bridges/reference/H47-henday-manning-drive NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway, clearance;
  * 2019 aerial: retaining walls and joints (abutment stations, skews), lane lines, gore hatching, lamps, which stand over the piers;
  * 2018 LiDAR: the straddle beam under SE2, 31 m long with its top near deck level.
Assumed (flagged): girder count and depth, weathering steel, columns, 5.4 m clearance where none is published, one skew per deck (the
two ends of EN2, SE1 and SE2 differ on the aerial), the straddle beam's depth and columns, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H47", "Henday / Manning Drive"
DATUM = 660.00
F = "H47-henday-manning-drive"
LAT0, LON0 = 53.6345, -113.3943
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h47-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h47_henday_manning_drive"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 900.0
MAXAPP = 350.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # retaining walls: no slope over the roads and tracks below

CHAINS = {
    "nb": dict(ways=[1456798065, 82659888, 82659897], far=MAIN_W, inner=True),
    "sb": dict(ways=[554101455, 82659911, 458503914], far=MAIN_W, inner=True),
    "en": dict(ways=[34720038, 82659896, 82659908, 82659905, 82659893], far=RAMP_W),
    "se": dict(
        ways=[82659903, 82659901, 82659921, 195806123, 195806125, 82659924, 82659885],
        far=RAMP_W,
    ),
}
YH = {
    "henday": [82659920, 309352151],
    "ramps": [82659881, 621847256, 82659922, 135718773, 517191480, 82659887, 135615579],
}
RAIL = []
BASE = dict(r=0.7, cap_mid=True, lanes=1, lamps=0.0, dmax=2.9, bare=())
STEEL, CONCRETE = dict(BASE, gsw="RUST"), dict(BASE, gsw="CONCD", dmax=2.4)
DECKS = [
    dict(STEEL, name="N", ab="85097-1 N", chain="nb", way=82659888, skew=0.16, a0=4.2, spans=(41.207, 60.808), wd=14.3, t=(-7.5, 6.8), carriage=13.7,
         n=5, cols=[-4.4, 3.7], clr=5.4),
    dict(STEEL, name="S", ab="85097-2 S", chain="sb", way=82659911, skew=0.16, a0=5.4, spans=(60.808, 41.207), wd=14.3, t=(-7.2, 7.1), carriage=13.7,
         n=5, cols=[-4.1, 4.0], clr=5.4),
    dict(STEEL, name="EN1", ab="85097-6 EN1", chain="en", way=82659896, skew=0.1, a0=8.5, spans=(62.796,), wd=14.7, t=(-6.4, 8.3), carriage=14.1,
         n=5, cols=[], inner=0, clr=5.4),
    dict(STEEL, name="EN2", ab="85097-7 EN2", chain="en", way=82659905, skew=-0.4, a0=15.2, spans=(45.818, 63.305), wd=14.8, t=(-5.0, 9.8), carriage=14.2,
         n=5, cols=[-1.7, 6.5], inner=0, clr=5.4),
    dict(STEEL, name="SE1", ab="85097-3 SE1", chain="se", way=82659901, skew=0.1, a0=6.8, spans=(60.8, 42.4), wd=15.0, t=(-6.5, 8.5), carriage=14.4,
         n=5, cols=[-3.1, 5.1], inner=0, clr=7.6),
    dict(CONCRETE, name="SE2", ab="85097-4 SE2", chain="se", way=195806123, skew=0.05, a0=8.4, spans=(48.0, 48.4), wd=15.2, t=(-6.1, 9.1), carriage=14.6,
         n=6, cols=[-11.6, 16.4], shafts=(1.2, [(-13.0, -10.2), (15.0, 17.8)]), inner=0, clr=6.1),
    dict(CONCRETE, name="SE3", ab="85097-5 SE3", chain="se", way=82659924, skew=-0.1, a0=-2.1, spans=(35.0, 31.2), wd=14.7, t=(-5.3, 9.4), carriage=14.1,
         n=6, cols=[-2.0, 6.1], inner=0, clr=8.2),
]  # fmt: skip
MARKS = {
    "N": dict(yellow=[2.0], dash=[-1.4], solid=[-5.4], lamps=[(46.0, 1)]),
    "S": dict(yellow=[4.9], dash=[1.3], solid=[-2.4], lamps=[(67.0, 1)]),
    "EN1": dict(yellow=[1.8], solid=[-3.2], hatch=(6.9, 2.0, 18.2)),
    "EN2": dict(yellow=[1.0], solid=[-3.8], hatch=(6.9, 1.2, 18.2), lamps=[(61.5, -1)]),
    "SE1": dict(
        yellow=[3.3], solid=[-1.5], strips=[(6.2, 6.6, 0.85)], lamps=[(66.0, -1)]
    ),
    "SE2": dict(
        yellow=[3.0], solid=[-2.0], strips=[(6.5, 6.9, 0.85)], lamps=[(56.0, -1)]
    ),
    "SE3": dict(yellow=[2.2], solid=[-2.6], strips=[(5.7, 6.1, 0.85)]),
}


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _straddle(m):
    """SE2's beam: it runs past both deck edges to a column each side of the EN ramp (top levels from the 2018 LiDAR)."""
    roads, lay = LAST
    d = [x for x in DECKS if x["name"] == "SE2"][0]
    ax, L = roads["se"]["ax"], lay["SE2"]
    q, k = L["base"] + L["piers"][0], L["k"]
    bot = d["ydeck"](L["piers"][0]) - 3.6
    P = lambda t, y, o: ax.p3(q + k * t + o, t, y)
    t0, t1, y0, y1, h = -13.2, 18.0, 681.6 - DATUM, 680.4 - DATUM, 1.6
    c = P((t0 + t1) / 2, (bot + y0) / 2, 0.0)
    for f in (
        [P(t0, y0, -h), P(t1, y1, -h), P(t1, y1, h), P(t0, y0, h)],
        [P(t0, bot, -h), P(t1, bot, -h), P(t1, bot, h), P(t0, bot, h)],
        [P(t0, bot, -h), P(t1, bot, -h), P(t1, y1, -h), P(t0, y0, -h)],
        [P(t0, bot, h), P(t1, bot, h), P(t1, y1, h), P(t0, y0, h)],
        [P(t0, bot, -h), P(t0, bot, h), P(t0, y0, h), P(t0, y0, -h)],
        [P(t1, bot, -h), P(t1, bot, h), P(t1, y1, h), P(t1, y1, -h)],
    ):
        m.poly(f, CONC, c)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    _straddle(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
