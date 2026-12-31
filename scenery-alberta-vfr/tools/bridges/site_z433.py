"""Z433 Camrose Drive over CN, and the CN trestle: Camrose Drive over the CN line and Stoney Creek (Alberta 80600-1, 1985), and the two CN timber trestles north of it

Sourced (docs/edmonton-bridges/reference/Z433-camrose-drive NOTES.md, geometry.json):
  * plan: OSM (the railway moved 1.1 m sideways to the line the 2018 LiDAR shows); levels, deck edges and trestle ends: 2018 LiDAR
  * Alberta Structure-Export.csv: 30.5 + 34.5 + 34.5 + 34.5 + 30.5 m, concrete, 10.1 m clear roadway
  * Google Street View, June 2026: concrete barrier, separate walk with a steel railing and lamps on the north side
  * a public photo sphere at the main trestle, August 2025: black timber bents braced across and along the track, horizontal members at about 4 m, grey pipe handrail on the east side
Assumed (flagged): Camrose Drive girders, columns and abutment stations; bent count and spacing; the lower trestle beside the bridge drawn like the main one; both footbridges.
"""

import sys

from bridgelib import *
import interchange
from trestle import timber_deck

CODE, TITLE = "Z433", "Camrose Drive over CN, and the CN trestle"
DATUM = 714.00
F = "Z433-camrose-drive"
LAT0, LON0 = 52.9985, -112.8327
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z433-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z433_camrose_drive"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True
KEEP_CLEAR = True  # no slope over what the bridge crosses
RAIL_SW = RAILSTEEL
NEAR_FIT = 27.0  # no first returns (vehicles, trains) in the approach levels

CHAINS = {
    "T": dict(
        ways=[336648923, 336648922, 336648921, 291431112, 253388153],
        far=5.4,
        rail=(0.0,),
        off=1.1,
        app=(90.0, 90.0),
    ),
    "C": dict(ways=[-249321565, 247956543, 249322003], far=11.0, app=(90.0, 90.0)),
}
YH = {"under": []}
RAIL = []
DECKS = [
    dict(name='T2', ab='', chain='T', way=336648922, a0=-4.5, skew=0.0, spans=(4.00, 4.00, 4.00, 4.00, 4.00, 4.00, 4.00, 4.00, 4.00, 4.00,), over=[(16.0, 4.0)], wd=5.0, n=2, cols=[-1.0, 0.0, 1.0], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(16.35, 16.35), rail=(0.0,), lanes=1, draw=timber_deck, timber=dict({})),
    dict(name='T', ab='', chain='T', way=291431112, a0=-1.0, skew=0.0, spans=(4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12, 4.12,), over=[(49.8, 4.0)], wd=5.0, n=2, cols=[-1.0, 0.0, 1.0], gsw='BLACKST', dmax=1.0, clr=0.5, lamps=0.0, level=(16.75, 17.15), rail=(0.0,), lanes=1, draw=timber_deck, timber=dict(rail=(-1,))),
    dict(name='C', ab='80600-1', chain='C', way=247956543, a0=18.0, skew=0.0, spans=(30.5, 34.5, 34.5, 34.5, 30.5), wd=15.2, t=(-6.3, 8.9), n=5, cols=[-3.0, 5.6], cap_mid=True, r=0.7, gsw='CONC', dmax=1.8, clr=6.5, lamps=45.0, level=(25.4, 24.05, 22.6), lanes=2, carriage=10.1, t_c=-0.35, inner=0, sidewalk=1, sidewalk_w=2.6),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def _extra(m):
    """The two small footbridges over Stoney Creek: planks on beams with railings."""
    fr = Frame(LAT0, LON0)
    for way, off, y in ((287219099, -2.5, 3.9), (982176721, 1.0, 3.8)):
        ax = fr.axis(find_way(F, way))
        ax = Axis([ax.en(q, off) for q in ax.cum])
        ribbon(m, ax, 0.0, ax.L, -1.2, 1.2, y - 0.12, y, TIMBER, step=12.0)
        for t in (-0.9, 0.9):
            ribbon(
                m, ax, 0.0, ax.L, t - 0.12, t + 0.12, y - 0.5, y - 0.12, RUST, step=12.0
            )
            railing(
                m,
                ax,
                0.1,
                ax.L - 0.1,
                t * 1.25,
                y,
                h=1.1,
                post_step=2.0,
                sw_post=TIMBER,
                post_w=0.1,
            )


def build():
    out = interchange.build(THIS)
    _extra(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
