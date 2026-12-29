"""B286 Cargill canola crush plant, 46296 Range Road 200, southeast of Camrose.

Sourced: plan from the Esri aerial, corrected for its lean; heights from Street View (June 2026, from the plant's gate on Range Road
200), by angle and distance from the aerial, and from shadows, good to about 2 m.  There is no LiDAR here.  The ground is the
sim's own (measured 2026-12-29).
Assumed: the backs of the buildings, bracing, pipe racks and the small tanks.  Not modelled: the addition under construction and
the tanks newer than the aerial.
"""

from millparts import *

LAT0, LON0, DATUM = 52.9791, -112.7706, 743.3


def build():
    b = Low()
    # two concrete silos
    for n in (75.0, 56.0):
        cyl(b.m, 34.0, n, 9.45, 9.45, BASE, 38.0, PIERBEIGE, 24)
        cyl(b.m, 34.0, n, 9.7, 9.7, 37.0, 38.2, GREY, 24)
    leg(b, 34.0, 65.5, 2.0, 38.25, 53.5, 5.0)
    # four steel bins, a small one, and the gallery along their tops
    for n in (19.2, -8.4, -35.0, -72.2):
        bin_(b, 33.3, n, 12.2, 24.5, 31.5)
    bin_(b, 26.5, -53.0, 5.6, 14.5, 17.5, sides=16)
    leg(b, 36.0, 38.7, 3.2, BASE, 50.0, 5.5)
    gallery(b, (37.3, 34.6, 35.4), (37.3, 34.6, -88.5), 2.4, 3.0)
    for n in (-87.0, -53.0):
        leg(b, 37.3, n, 1.6, BASE, 34.5, 5.5, head=False)
    for n in (19.2, -8.4, -35.0, -72.2):
        spouts(b, (37.3, 34.7, n), [(34.0, 31.3, n)], w=0.8)
    spouts(b, (36.0, 49.0, 38.7), [(34.0, 38.3, 56.0), (37.3, 36.0, 30.0)], w=0.7)
    # railcar and truck loading building, three oil tanks, the gallery between them
    b.box(-32.7, 2.9, 12.3, 75.5, 13.0, WHITEST, CONC, trim=GREY)
    for e0, e1 in ((-30.5, -20.5), (-16.5, -6.5)):
        b.wall((e0, 12.3), (e1, 12.3), 0.0, 6.5, DGREY, 0.06)
        b.wall((e1, 75.5), (e0, 75.5), 0.0, 6.5, DGREY, 0.06)
    for n in (70.0, 43.0, 16.5):
        bin_(b, -68.5, n, 9.3, 12.0, 13.4, WHITEST, CONC, 22)
    gallery(b, (-68.5, 14.0, 44.0), (32.7, 14.0, 44.0), 1.8, 1.9, GREY, (0.2, 0.8))
    # seed preparation and extraction
    b.gable(60.7, 123.7, 14.0, 37.7, 26.0, 30.0, CONC, GREY, along="u", trim=GREY)
    b.box(60.75, 92.7, 37.75, 48.7, 27.0, CONC, GREY)
    b.box(61.5, 123.0, 6.0, 13.95, 19.5, CONC, GREY)
    gallery(b, (39.3, 27.5, 41.0), (60.6, 27.5, 41.0), 1.8, 2.0, GREY)
    for i in range(5):
        bin_(b, 92.0 + 7.5 * i, -3.0, 2.5, 10.0, 11.2, RAILSTEEL, WHITEST, 12)
    b.post(86.0, 128.0, 1.5, 5.4, 0.0, 7.0, GREY)
    # the tall striped building and its low link
    E0, E1, N0, N1 = 167.7, 202.7, 25.5, 48.5
    b.gable(E0, E1, N0, N1, 26.0, 29.5, WHITEST, STNBLUE, along="u", trim=DKGREEN)
    for i in range(4):
        for a, c in (
            ((E0 + 1.0 + 9.7 * i, N0), (E0 + 4.8 + 9.7 * i, N0)),
            ((E1 - 1.0 - 9.7 * i, N1), (E1 - 4.8 - 9.7 * i, N1)),
        ):
            b.wall(a, c, 0.0, 25.6, DKGREEN, 0.07)
    for i in range(3):
        b.wall(
            (E1, N0 + 1.6 + 8.0 * i), (E1, N0 + 5.4 + 8.0 * i), 0.0, 25.6, DKGREEN, 0.07
        )
        b.wall(
            (E0, N0 + 5.4 + 8.0 * i), (E0, N0 + 1.6 + 8.0 * i), 0.0, 25.6, DKGREEN, 0.07
        )
    b.box(123.75, 167.65, 29.6, 35.0, 11.0, STNBLUE, STNBLUE, 8.0)
    for e in (134.0, 145.0, 156.0):
        b.post(e, e + 0.5, 30.0, 34.6, BASE, 7.95, GREY)
    # meal storage, two white tanks, one more, coolers and the settling tank
    b.gable(93.7, 126.7, 64.6, 108.0, 9.5, 12.5, WHITEST, DKGREEN, along="v", trim=GREY)
    for n in (98.0, 77.0):
        bin_(b, 82.0, n, 7.4, 12.0, 14.0, WHITEST, CONC, 18)
    bin_(b, 167.5, 90.0, 5.6, 11.0, 13.2, WHITEST, CONC, 16)
    b.box(187.0, 204.0, 85.0, 99.0, 4.5, GREY, DGREY)
    cyl(b.m, 226.0, 95.0, 10.5, 10.5, BASE, 2.6, TAN, 22)
    # pipe racks and the stack
    gallery(
        b,
        (89.0, 11.0, 60.0),
        (207.0, 11.0, 60.0),
        2.0,
        1.6,
        GREY,
        (0.1, 0.35, 0.6, 0.85),
    )
    gallery(b, (127.0, 7.0, 86.5), (162.0, 7.0, 86.5), 1.4, 1.2, GREY, (0.3, 0.7))
    gallery(b, (207.0, 11.0, 61.2), (207.0, 11.0, 84.0), 1.6, 1.4, GREY, (0.8,))
    cyl(b.m, 209.5, 57.0, 1.3, 1.0, BASE, 30.5, RAILSTEEL, 14)
    # shop, office and warehouse on the north side
    b.gable(66.0, 101.0, 128.0, 175.0, 6.5, 9.0, WHITEST, CONC, along="v", trim=GREY)
    b.box(103.0, 122.0, 141.0, 155.0, 4.0, CONC, DGREY)
    b.windows((103.0, 141.0), (122.0, 141.0), 1.0, 2.5, 1.5, 3.0, lit=2)
    b.gable(227.0, 252.0, 134.0, 172.0, 6.0, 8.0, WHITEST, CONC, along="v", trim=GREY)
    # yard lights: a lit band over the loading doors and the plant's east doors
    b.m.mat = "glow"
    b.wall((-30.5, 12.3), (-6.5, 12.3), 7.0, 7.4, GLASS, 0.12)
    b.wall((E1, 33.0), (E1, 41.0), 3.4, 3.8, GLASS, 0.14)
    b.windows((61.5, 6.0), (123.0, 6.0), 12.0, 13.2, 1.8, 7.5, lit=2)
    b.m.mat = None
    return site(
        "B286",
        "Cargill canola crush plant, Camrose",
        LAT0,
        LON0,
        DATUM,
        [("br_b286_cargill_crush_plant", b.m)],
        330,
        views=[("a", 75.0, 8.0), ("b", 215.0, 30.0)],
    )
