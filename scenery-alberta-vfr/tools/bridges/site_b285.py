"""B285 Cargill Animal Nutrition, Ervick: the grain elevator and feed mill by the corner of Highways 13 and 21, west of Camrose.

Sourced: plan from the Esri aerial, corrected for its lean; heights and colours from Street View (May and July 2026), by angle and
distance from the aerial, good to about 1 m.  There is no LiDAR here.  The ground is the sim's own (measured 2026-12-29).
Assumed: the height of the three east bins (from their shadows), the backs of the buildings, bracing and spouts.
"""

from millparts import *

LAT0, LON0, DATUM = 53.0205, -112.9488, 764.0


def build():
    b = Low()
    k = dict(trim=GREY, trim_h=0.4)
    # the old elevator
    b.box(-5.4, 20.3, 60.0, 70.2, 24.6, WHITEST, CONC, **k)
    leg(b, -1.5, 65.5, 1.5, 24.65, 37.0, 4.0)
    cyl(b.m, 4.5, 65.0, 2.6, 0.9, 27.6, 31.6, LEG, 12)
    spouts(b, (-1.5, 36.5, 65.5), [(4.5, 31.4, 65.0)])
    spouts(
        b,
        (4.5, 30.5, 65.0),
        [(4.5 + 4.2 * i, 24.7, 65.0 + 3.9 * j) for i in (-1, 0, 1, 3) for j in (-1, 1)],
    )
    # the truck shed on its north side and the rail shed on its south side
    b.box(-3.0, 15.0, 70.25, 77.0, 7.5, CONC, CONC)
    b.m.mat = None
    b.wall((-3.0, 76.0), (-3.0, 71.5), 0.0, 5.0, DGREY, 0.06)
    for e in (-31.0, -22.0, -13.0, -3.6):
        for n in (45.6, 59.3):
            b.post(e, e + 0.5, n - 0.25, n + 0.25, BASE, 7.6, GREY)
    b.post(-31.4, -2.7, 45.2, 59.8, 7.6, 8.4, WHITEST)
    # the mill: tall block, its raised part, the lower block behind
    b.box(-17.0, 0.0, 27.8, 37.8, 27.3, WHITEST, CONC, **k)
    b.box(-15.0, -4.0, 27.7, 30.2, 30.6, WHITEST, CONC, 27.25)
    b.box(-16.0, 0.0, 15.6, 27.75, 19.3, CONC, CONC, **k)
    b.box(-16.98, -14.0, 24.6, 27.76, 21.8, CONC, CONC, 19.2)
    leg(b, -9.0, 31.5, 1.5, 27.35, 38.9, 4.0)
    leg(b, -11.0, 25.6, 1.4, 19.35, 32.4, 4.0)
    spouts(
        b,
        (-9.0, 37.6, 31.5),
        [
            (-14.5, 27.4, 36.5),
            (-3.0, 27.4, 36.5),
            (-9.0, 27.4, 36.5),
            (-8.0, 26.6, 19.5),
        ],
    )
    spouts(b, (-11.0, 32.0, 25.6), [(-8.0, 26.0, 19.5)])
    cyl(b.m, -8.0, 19.5, 1.9, 0.6, 23.6, 26.8, LEG, 12)
    spouts(
        b,
        (-8.0, 25.2, 19.5),
        [(-8.0 + 5.5 * i, 19.4, 19.5 + 3.0 * j) for i in (-1, 0, 1) for j in (-1, 1)],
    )
    for y in (8.0, 11.5, 15.0):  # stair landings on the west face
        b.post(-18.6, -17.05, 26.0, 29.4, y, y + 0.2, LEG)
        b.post(-18.6, -18.5, 26.0, 29.4, y + 1.0, y + 1.1, LEG)
    # four small bins between the mill and the rail shed, with their own distributor
    for e, n in ((-9.5, 42.6), (-4.6, 42.4), (0.2, 42.0), (3.4, 38.2)):
        bin_(b, e, n, 2.25, 14.4, 15.4, CONC, CONC, 14)
    leg(b, -4.6, 42.4, 0.9, 15.45, 21.0, 3.0)
    spouts(
        b,
        (-4.6, 20.4, 42.4),
        [(-9.5, 15.2, 42.6), (0.2, 15.2, 42.0), (3.4, 15.2, 38.2)],
    )
    spouts(b, (-9.0, 32.0, 31.5), [(-4.6, 21.0, 42.4)])
    # three big bins east of the old elevator
    for e in (26.0, 36.3, 46.6):
        bin_(b, e, 64.8, 4.7, 18.0, 20.3, RAILSTEEL, RAILSTEEL, 18)
    gallery(b, (20.4, 21.0, 64.8), (48.0, 21.0, 64.8), 1.2, 1.2)
    # the truck driveway in front
    b.gable(-63.5, -17.1, 17.5, 44.0, 4.8, 7.2, WHITEST, CONC, along="u", trim=GREY)
    for n0, n1 in ((21.0, 26.0), (33.0, 38.5)):
        b.wall((-63.5, n1), (-63.5, n0), 0.0, 4.4, DGREY, 0.06)
        b.m.mat = "glow"
        b.wall((-63.5, n1 - 0.4), (-63.5, n0 + 0.4), 4.0, 4.3, GLASS, 0.12)
        b.m.mat = None
    # office, small shed, shed to the north
    b.box(-20.5, 2.6, 1.0, 12.7, 4.3, TAN, DGREY)
    b.windows((-20.5, 1.0), (2.6, 1.0), 1.0, 2.6, 1.6, 3.2, lit=2)
    b.windows((-20.5, 12.7), (-20.5, 1.0), 1.0, 2.6, 1.6, 3.2, lit=2)
    b.box(2.7, 9.6, 11.5, 17.0, 4.0, WHITEST, CONC)
    b.gable(-27.0, -10.5, 103.0, 114.0, 4.0, 5.6, CONC, CONC, along="u", trim=GREY)
    return site(
        "B285",
        "Cargill elevator, Ervick",
        LAT0,
        LON0,
        DATUM,
        [("br_b285_cargill_ervick", b.m)],
        110,
        views=[("a", 280.0, 6.0), ("b", 225.0, 25.0)],
    )
