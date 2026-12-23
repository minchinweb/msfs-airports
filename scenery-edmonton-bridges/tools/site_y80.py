"""Y80 CN over 50 Street: Alberta 82248-1 (B280), the two-track CN Wainwright Subdivision over 50 Street (1996).

Sourced (docs/edmonton-bridges/reference/Y80-cn-50-street, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json; the deck and both tracks are set about 1 m south of the OSM lines, where the 2018 LiDAR has them;
  * heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: four spans of 13.9, 17.4, 17.4 and 13.9 m, PB (precast concrete beams), 10.1 m gross width;
  * 2014 street photo: two rectangular shafts per pier without a cap, beam depth, 5.5 m posted clearance.
Assumed (flagged): beam count, shaft width across the deck.  The refuge bays on the railing are left out.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y80", "CN over 50 Street"
DATUM = 651.0
F = "Y80-cn-50-street"
LAT0, LON0 = 53.58353, -113.4183
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y80-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y80_cn_50_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 340.0, 8.0)]
PREVIEW_SPAN = 260.0
MAXAPP = 60.0
RAMP_W = 8.6
MAIN_W = 11.0
DSM_NEAR = 12.0

APPROACH_T = True  # the approaches meet the deck, off-centre on its OSM line

TRACKS = (-0.95, 3.95)  # offsets from the south track's OSM line
CHAINS = dict(
    cn=dict(
        ways=[1308613062, 37835721, 37835722], far=MAIN_W, rail=TRACKS, app=(60.0, 60.0)
    )
)
YH = {"sb": [459355477], "nb": [1464562501], "path": [1316300050]}
RAIL = []
DECKS = [
    dict(ab="82248-1", name="CN", chain="cn", way=37835721, a0=7.9, spans=(13.9, 17.4, 17.4, 13.9), wd=10.1, t=(-3.55, 6.55),
         gsw="CONC", lanes=0, rail=TRACKS, clr=5.5, dmax=1.3, lamps=0.0, n=6, cols=[-0.9, 3.9],
         shafts=(0.65, [(-2.6, 0.7), (2.3, 5.6)])),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
