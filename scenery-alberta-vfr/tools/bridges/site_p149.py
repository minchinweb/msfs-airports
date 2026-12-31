"""P149 102 Street stop: see lrtlib.stop_site (plain platforms and canopies; their detail is assumed).

The pedway over 102 Avenue at the stop (OSM way 362659375) is drawn here: clearing the photogrammetry under the stop cuts the sim's own in
half and left its end hanging down as a spike (seen in the sim, 2026-12-29).  Its height, width and glass walls are assumed; no LiDAR there.
"""

from bridgelib import CONC, GLASSLT, prism
import exclusions
from lrtlib import stop_site

PEDWAY = (-22.3, -12.5), (-21.6, 6.7)  # metres east, north of the stop's middle
WIDTH, FLOOR, ROOF = 4.8, 5.6, 9.0


def build():
    res = stop_site("P149")
    exclusions.pieces(
        res
    )  # before the pedway is added: nothing is to be cleared for it
    (x0, y0), (x1, y1) = PEDWAY
    _name, m0, lower, _size = res["parts"][0]
    for m in (m0, *(x[1] for x in lower)):
        for lo, hi, w, sw in (
            (FLOOR, FLOOR + 0.6, WIDTH, CONC),
            (FLOOR + 0.6, ROOF - 0.5, WIDTH - 0.3, GLASSLT),
            (ROOF - 0.5, ROOF, WIDTH, CONC),
        ):
            h = w / 2
            prism(
                m, [(x0 - h, y0), (x0 + h, y0), (x1 + h, y1), (x1 - h, y1)], lo, hi, sw
            )
    return res
