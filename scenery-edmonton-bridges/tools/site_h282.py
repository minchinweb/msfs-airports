"""H282 Henday / Petroleum Way (2016): Alberta 77416-2, -3 and -4, the Henday carriageways and the Highway 16 W-S ramp over
Petroleum Way, just south of H50.

Sourced (docs/edmonton-bridges/reference/H282-petroleum-way NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM ways (N 318017028, S 377624301, WS 525545899).  The ramp lane 445256280 is on the N deck: one surface on the 2018 LiDAR,
    one OSM outline, and a clear roadway of 31.4 m;
  * heights, deck edges and the middle of the opening (abutment stations): 2018 LiDAR;
  * Alberta Structure-Export.csv: one NU span each (29.4, 29.4, 29.9 m), WS skew 11 deg, clear roadway, clearance.
Assumed (flagged): girder count and depth, evenly spaced lane lines, 4:1 slopes, no lamps.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "H282", "Henday / Petroleum Way"
DATUM = 665.00
F = "H282-petroleum-way"
LAT0, LON0 = 53.5587, -113.3444
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h282-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h282_henday_petroleum_way"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 400.0
RAMP_W = 8.6
MAIN_W = 14.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
APPROACH_HOLD = 12.0  # full deck width to where the ramp lane leaves the N deck

# the Henday roads and the ramp run north to the points where H50's roads end, so nothing fades there
CHAINS = {
    "nb": dict(ways=[367274651, 318017028, 368769210], far=MAIN_W, inner=True, app=(170.0, 1000.0)),
    "sb": dict(ways=[376268943, 377624301, 1288242343], far=MAIN_W, inner=True, app=(1000.0, 400.0)),
    "ws": dict(ways=[32831646, 525545899, 525545894], far=11.0),
    "ramp_in": dict(ways=[32835021], far=RAMP_W),
    "ramp_out": dict(ways=[496879049], far=RAMP_W),
}  # fmt: skip
YH = {"petroleum": [32829888]}
RAIL = []
BASE = dict(gsw="CONCD", cols=[], r=0.6, dmax=1.8, lamps=0.0)
DECKS = [
    dict(BASE, name="N", ab="77416-2 N", chain="nb", way=318017028, a0=6.4, spans=(29.4,), wd=32.5, t=(-25.5, 7.0), lanes=6, n=13, clr=6.5),
    dict(BASE, name="S", ab="77416-3 S", chain="sb", way=377624301, a0=12.6, spans=(29.4,), wd=18.0, t=(-10.5, 7.5), lanes=3, n=7, clr=7.2),
    dict(BASE, name="WS", ab="77416-4 WS", chain="ws", way=525545899, a0=5.7, skew=0.175, spans=(29.9,), wd=14.0, t=(-7.0, 7.0), lanes=2, n=6, clr=6.1),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
