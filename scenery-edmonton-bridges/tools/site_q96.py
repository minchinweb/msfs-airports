"""Q96 QE2 / Airport Road: Airport Road over the QE2 (Highway 2) at Edmonton International, one four-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Q96-qe2-airport-road NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels: NRCan's 30 m model and Alberta's deck height (_Levels below; no LiDAR here); deck edges: Alberta's width;
  * Alberta Structure-Export.csv (75066-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps every 45 m on the north side (street photos show them on the bridge, not their exact places), the median barrier, and all levels as described above.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q96", "QE2 / Airport Road"
DATUM = 718.00
F = "Q96-qe2-airport-road"
LAT0, LON0 = 53.3088, -113.5489
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q96-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q96_qe2_airport_road"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below

CHAINS = {
    "W": dict(ways=[764285857, 475820018, 31708961, 1275498153, 479687403, 479687400], far=8.4, app=(90.0, 90.0)),
    "E": dict(ways=[475818528, 764285839, 103596617, 475820019, 537266146, 479687408, 764285879], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [23191812, 174974165, 297609618, 537266145]}
RAIL = []
DECKS = [
    dict(name='W', ab='75066-1', chain='W', way=31708961, a0=6.9, skew=0.0, spans=(45.1, 45.1, 45.1, 45.1), wd=10.2, t=(-5.65, 4.55), n=4, cols=[-1.0], cap_mid=True, r=0.9, gsw='CONCD', dmax=2.0, clr=5.0, lamps=0.0, bare=(1,), lanes=1, carriage=9.6),
    dict(name='E', ab='75066-1', chain='E', way=103596617, twin='W', skew=0.0, spans=(45.1, 45.1, 45.1, 45.1), wd=10.2, t=(-5.65, 4.55), n=4, cols=[-1.0], cap_mid=True, r=0.9, gsw='CONCD', dmax=2.0, clr=5.0, lamps=0.0, bare=(1,), lanes=1, carriage=9.6),
]  # fmt: skip
MARKS = {
    "W": dict(dash=[0.0], solid=[-3.6], yellow=[3.6], lamps=[(29.5, -1), (74.6, -1), (119.7, -1), (164.8, -1)], strips=[(3.9, 4.55, 0.6)]),
    "E": dict(dash=[0.0], solid=[-3.6], yellow=[3.6], strips=[(3.9, 4.55, 0.6)]),
}

THIS = sys.modules[__name__]


def sample():
    import lidar_pil

    lidar_pil.Grid = _Levels
    interchange.sample(THIS)


# Levels, metres (no LiDAR here): station along the westbound way against the road and the open ground beside it (MRDEM 30 m, Alberta deck height)
ROAD = [(-452, 721.8), (-124, 724.6), (0, 725.6), (97, 726.0), (194, 725.6), (246, 725.0), (348, 723.6), (480, 720.5), (573, 719.0)]
PLAIN = [(-300, 721.2), (-60, 719.5), (0, 718.2), (194, 718.2), (300, 718.6), (600, 719.0)]


class _Levels:
    """Stands in for the LiDAR clips in interchange.sample(): the road on a 4:1 bank, open ground elsewhere."""

    def __init__(self, path):
        self.top = "dsm" in str(path)
        self.fr = Frame(LAT0, LON0)
        self.ax = self.fr.axis(find_way(F, 31708961))
        self.road, self.plain = profile(ROAD), profile(PLAIN)

    def at(self, lat, lon):
        e, n = self.fr.en(lat, lon)
        a = self.ax
        e0, n0, de, dn = a.at(0.0)  # the way is straight
        s = (e - e0) * de + (n - n0) * dn
        d = abs(-(e - e0) * dn + (n - n0) * de - 4.55)  # from the middle of the pair
        low = self.plain(s)
        if 6.9 < s < 187.3 and not (self.top and d < 10.2):
            return low
        return max(low, self.road(s) - max(0.0, d - 12.0) / 4)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
