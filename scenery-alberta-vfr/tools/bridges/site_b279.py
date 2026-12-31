"""B279 New Apostolic Church, 8735 Connors Road NW.

Sourced: plan from OSM way 322973683; roof shape and levels from the 2018 LiDAR (ridge 7.9 m, eaves 4.6 m); brown shingles, the white box on the
ridge and its thin spire's shadow from the 2019 aerial; orange brick, white trim, a pale centre panel and the white canopy on the east front
from Mapillary 334909024889784 (2018).  Assumed: the spire's height (13 m; the LiDAR sees 10.4 m), the side windows.
"""

from lowrise import *

LAT0, LON0, DATUM = 53.526996, -113.46257, 665.50


def build():
    b = Low()
    B = BUFF
    b.gable(-6.8, 13.0, -6.7, 3.7, 4.6, 7.9, B, BRONZE, "u", at=-1.5, over=0.5)
    b.gable(-6.7, 0.0, -1.6, 5.0, 4.5, 6.9, B, BRONZE, "v", at=-3.3, over=0.4)
    b.wall((13.0, -3.4), (13.0, 0.4), 0.0, 6.3, CREAM, 0.08)
    b.wall((13.0, -2.7), (13.0, -0.3), 0.0, 2.3, WHITE, 0.14)
    b.box(12.8, 14.6, -3.8, 0.8, 3.1, WHITE, WHITE, y0=2.8)
    b.windows((-6.0, -6.7), (12.4, -6.7), 1.3, 3.6, 1.0, 3.0, trim=WHITE)
    b.windows((12.4, 3.7), (0.6, 3.7), 1.3, 3.6, 1.0, 3.0, trim=WHITE)
    b.post(8.4, 10.1, -2.3, -0.7, 7.0, 9.6, WHITE)
    b.pyramid(9.25, -1.5, 0.75, 9.6, 13.0, WHITE)
    return site(
        "B279",
        "New Apostolic Church",
        LAT0,
        LON0,
        DATUM,
        [("br_b279_new_apostolic", b.m)],
        24,
        views=[("a", 100.0, 16.0), ("b", 320.0, 30.0)],
    )
