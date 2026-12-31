"""H47 (east part): the Henday between Manning Drive and 153 Avenue (2016), eight Alberta structures: 85099-1 and -2 over 18 Street (the
future Victoria Trail and LRT), 85100-1 and -2 over the CN Vegreville line, 85098-1 to -4 over the CN Coronado line.

Sourced (docs/edmonton-bridges/reference/H47-henday-cn-victoria-trail NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway, clearance;
  * 2019 aerial: retaining walls and joints (abutment stations, skews), lane lines.
Assumed (flagged): 85100-2 drawn as two decks side by side (Henday and ramp), the 36 m spans of 85099 at the east end over 18 Street,
girder count and depth, columns, 7.0 m clearance over the railways (none is published), no lamps, 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H47", "Henday over Victoria Trail and CN"
DATUM = 650.00
F = "H47-henday-cn-victoria-trail"
LAT0, LON0 = 53.6272, -113.3752
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h47e-samples.json"
STEP = 2.0  # the CN decks are only 15 to 21 m long
LAST = None
MODEL = "br_h47_henday_cn_victoria_trail"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 1300.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 14.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # retaining walls: no slope over the roads and tracks below

CHAINS = {
    "nb": dict(ways=[103484791, 984139001, 309352148, 309352156, 309352155, 758869442, 445262367, 984139002, 984139003, 309352154, 309352151],
               far=MAIN_W, inner=True),
    "sb": dict(ways=[82659920, 309352146, 309352159, 309352150, 309352147, 984139011, 984139000, 309352157, 984138999, 309352149],
               far=MAIN_W, inner=True),
    "wn": dict(ways=[82659891, 309352144, 496894586, 309352160], far=RAMP_W),
    "se": dict(ways=[496894584, 309352152, 309352158, 445262365, 445262366], far=RAMP_W),
}  # fmt: skip
YH = {"st18": [368633863, 288107490]}
RAIL = [37836161, 518448948]
BASE = dict(gsw="CONCD", r=0.6, cap_mid=True, lanes=1, lamps=0.0)
RAILWAY = dict(BASE, cols=[], dmax=1.1, clr=7.0, bare=())
DECKS = [
    dict(BASE, name="VN", ab="85099-1 N", chain="nb", way=309352148, skew=-0.88, a0=13.8, spans=(36.0, 52.0), wd=18.2, t=(-10.9, 7.3), carriage=17.6,
         n=7, cols=[-7.8, -1.8, 4.2], dmax=2.6, clr=8.4, bare=()),
    dict(BASE, name="VS", ab="85099-2 S", chain="sb", way=309352157, skew=-0.76, a0=9.5, spans=(49.0, 36.0), wd=18.2, t=(-9.2, 9.0), carriage=17.6,
         n=7, cols=[-6.1, -0.1, 5.9], dmax=2.5, clr=8.4, bare=()),
    dict(RAILWAY, name="GN", ab="85100-1 N", chain="nb", way=309352155, a0=4.8, spans=(15.0,), wd=18.3, t=(-11.0, 7.3), carriage=17.7, n=8),
    dict(RAILWAY, name="GS", ab="85100-2 S", chain="sb", way=309352150, a0=11.0, spans=(15.0,), wd=12.9, t=(-5.6, 7.3), carriage=12.3, n=6, bare=(-1,)),
    dict(RAILWAY, name="GR", ab="85100-2 S ramp", chain="se", way=445262365, twin="GS", skew=0.0, spans=(15.0,), wd=10.9, t=(-7.0, 3.9), carriage=10.3,
         n=5, bare=(1,)),
    dict(RAILWAY, name="CN", ab="85098-1 N", chain="nb", way=309352154, skew=-0.86, a0=5.2, spans=(20.0,), wd=14.7, t=(-7.3, 7.4), carriage=14.1, n=6),
    dict(RAILWAY, name="CS", ab="85098-2 S", chain="sb", way=309352146, skew=-0.88, a0=7.3, spans=(20.7,), wd=14.9, t=(-7.2, 7.7), carriage=14.3, n=6),
    dict(RAILWAY, name="CWN", ab="85098-3 WN", chain="wn", way=309352144, skew=-0.93, a0=6.6, spans=(20.3,), wd=11.2, t=(-5.3, 5.9), carriage=10.6, n=5,
         inner=0),
    dict(RAILWAY, name="CSE", ab="85098-4 SE", chain="se", way=309352152, skew=-0.87, a0=8.6, spans=(19.5,), wd=11.6, t=(-6.1, 5.5), carriage=11.0, n=5,
         inner=0),
]  # fmt: skip
MARKS = {
    "VN": dict(yellow=[3.8], dash=[0.0, -3.7], solid=[-7.4]),
    "VS": dict(yellow=[5.7], dash=[2.2, -1.6], solid=[-5.2]),
    "GN": dict(yellow=[3.6], dash=[0.0, -3.7], solid=[-7.4]),
    "GS": dict(yellow=[4.0], dash=[0.2], solid=[-3.6]),
    "GR": dict(solid=[2.4, -2.9]),
    "CN": dict(yellow=[3.5], dash=[-0.2], solid=[-3.8]),
    "CS": dict(yellow=[4.5], dash=[1.0], solid=[-3.0]),
    "CWN": dict(yellow=[3.5], solid=[-2.2]),
    "CSE": dict(yellow=[3.0], solid=[-3.0]),
}


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
