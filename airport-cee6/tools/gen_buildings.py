"""Generate the houses, garages and hangars of Twin Island Air Park as flat-colour glTF models.
    python -I airport-cee6/tools/gen_buildings.py
Run gen_cee6.py afterwards; it writes the placements.

Sources: footprints from OSM; eave and ridge heights and ridge directions from the 2018 LiDAR (docs/cee6/fetch_lidar.py);
roof colours and hangar door rails from the Esri imagery; walls, doors and storeys from the April 2026 Street View along the
lane.  Buildings Street View does not show (behind trees or other buildings) have guessed walls: see docs/cee6/STATUS.md.
Keys are the last three digits of the OSM way (674158xxx).  Coordinates are the local frame of cee6.py.
"""

import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cee6 import (  # noqa: E402
    BEIGE,
    BLACK,
    BRICK,
    BROWNROOF,
    CONCRETE,
    CONTAINER,
    DKSHINGLE,
    LTMETAL,
    NAVYSIDE,
    RUST,
    TANSIDE,
    TEAL,
    TIMBER,
    WHITEMETAL,
    Mesh,
    gp,
    write_palette,
)

WHITE, TRIM, CREAM, STONE = gp.WHITE, gp.TRIM, gp.CREAM, gp.GREY
SKIRT = (
    -1.2
)  # walls run this far into the ground, for slopes the sim's terrain has and we don't


class Site:
    """One model.  Origin (x, y) in the local frame; wings are given in the same frame."""

    def __init__(self, x, y):
        self.x, self.y, self.m, self.rects = x, y, Mesh(), []

    def wing(self, x, y, w, d, eave, ridge, axis, wall, roof, hdg=0.0, ov=0.45):
        """A gabled block w wide (local x) and d deep (local z), its +z side facing heading `hdg`; ridge along `axis`.
        Later doors and windows go on this block."""
        m = self.m
        m.frame(x - self.x, y - self.y, hdg)
        self.w, self.d, self.eave = w / 2, d / 2, eave
        m.box(-w / 2, w / 2, SKIRT, eave, -d / 2, d / 2, wall, top=False)
        gp.gable_roof(
            m,
            -w / 2,
            w / 2,
            -d / 2,
            d / 2,
            eave,
            ridge - eave,
            axis,
            roof,
            wall,
            ov,
        )
        self.rects.append((x, y, w, d, hdg))
        return self

    def box(self, x, y, w, d, h, wall, roof, hdg=0.0):
        """A flat-roofed block."""
        m = self.m
        m.frame(x - self.x, y - self.y, hdg)
        self.w, self.d, self.eave = w / 2, d / 2, h
        m.box(-w / 2, w / 2, SKIRT, h, -d / 2, d / 2, wall, top=False)
        o = 0.15
        m.box(
            -w / 2 - o, w / 2 + o, h, h + 0.2, -d / 2 - o, d / 2 + o, roof, bottom=True
        )
        self.rects.append((x, y, w, d, hdg))
        return self

    def side(self, s):
        """Wall plane of the current block: f(ront, +z), b(ack), r(ight, +x), l(eft)."""
        return {
            "f": gp.face("z", self.d, 1),
            "b": gp.face("z", -self.d, -1),
            "r": gp.face("x", self.w, 1),
            "l": gp.face("x", -self.w, -1),
        }[s]

    def win(self, s, *at, w=1.4, y=(1.0, 2.1), frame=WHITE, panes=1):
        for a in at:
            self.m.window(self.side(s), a - w / 2, a + w / 2, *y, frame, panes)

    def door(self, s, a, sw=WHITE, lite=False):
        self.m.door(self.side(s), a - 0.5, a + 0.5, 2.1, sw, lite)

    def garage(self, s, a, w=2.7, h=2.3, sw=WHITE):
        self.m.garage_door(self.side(s), a - w / 2, a + w / 2, h, sw)

    def hangar_door(self, s, a, w, h, sw, leaves=4, rail=0.0):
        """Sliding leaves under a rail; `rail` metres of it stick out past the corners, as on the imagery."""
        f = self.side(s)
        self.m.panel(f, a - w / 2, a + w / 2, 0.0, h, 0.10, sw)
        for k in range(leaves + 1):
            b = a - w / 2 + w * k / leaves
            b = min(max(b, a - w / 2 + 0.06), a + w / 2 - 0.06)
            self.m.panel(f, b - 0.05, b + 0.05, 0.05, h - 0.05, 0.14, STONE)
        (o, t, n), e = f, w / 2 + rail
        p = [
            tuple(o[i] + t[i] * (a + k * e) + n[i] * 0.22 for i in range(3))
            for k in (-1, 1)
        ]
        self.m.strut(
            (p[0][0], h + 0.12, p[0][2]), (p[1][0], h + 0.12, p[1][2]), 0.11, STONE
        )
        if rail > 1:
            for q in p:
                self.m.strut((q[0], SKIRT, q[2]), (q[0], h + 0.1, q[2]), 0.07, STONE)

    def corners(self, sw=WHITE):
        for x in (-self.w, self.w):
            for z in (-self.d, self.d):
                self.m.box(
                    x - 0.08, x + 0.08, 0, self.eave - 0.02, z - 0.08, z + 0.08, sw
                )

    def chimney(self, x, z, h, sw=BRICK, r=0.45):
        self.m.box(x - r, x + r, SKIRT, h, z - r, z + r, sw)


def a_frame(s, a, w, h, wall, trim):
    """Steep decorative gable standing on the front wall over the entry (houses 61 and 13)."""
    m, z = s.m, s.d + 0.55
    m.poly_out([(a - w / 2, 0, z), (a + w / 2, 0, z), (a, h, z)], wall, (0, 0, 1))
    for k in (-1, 1):
        x = a + k * w / 2
        m.poly_out(
            [(x, 0, z), (a, h, z), (a, h, z - 1.5), (x, 0, z - 1.5)],
            trim,
            (k * h, w / 2, 0),
        )
        m.strut((x, 0, z + 0.03), (a, h, z + 0.03), 0.1, trim)
    f = ((0.0, 0.0, z), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0))
    m.door(f, a - 0.5, a + 0.5, 2.1, WHITE)
    m.window(f, a - 0.4, a + 0.4, h * 0.55, h * 0.55 + 1.0, trim)


def b160():
    s = Site(-109, -174)
    # two storeys, white siding, dark green shutters, a double garage in the front wing, brick chimney on the west wall
    s.wing(-108.6, -174.2, 17.7, 10.1, 5.6, 7.3, "x", WHITE, DKSHINGLE, 8.5)
    f = "f"
    s.win(f, -6.3, y=(3.9, 5.0), w=2.4, panes=2)
    s.win(f, 1.5, 5.4, y=(3.9, 5.0), w=2.4, panes=2)
    s.win(f, -5.9, w=3.0, panes=3)
    for a in (-7.8, -4.8, 0.0, 3.0, 3.9, 6.9):
        s.m.panel(s.side(f), a - 0.2, a + 0.2, 3.8, 5.1, 0.05, gp.GREEN)
    s.m.window(s.side(f), -2.6, -0.8, 1.2, 5.0, gp.GREEN)
    s.win("b", -6, -2, 2, 6, y=(3.9, 5.0))
    s.win("b", -5, 1, 5)
    s.chimney(-9.3, 0.5, 8.0)
    s.wing(-105.3, -167.6, 9.4, 4.2, 2.8, 3.6, "x", WHITE, DKSHINGLE, 8.5)
    s.garage("f", 1.2, 5.0)
    s.door("f", -3.2)
    return s


def b159():
    s = Site(-57, -183)
    # X-shaped bungalow: near-black siding, pale metal roof
    s.wing(-56.8, -183.8, 28.6, 9.0, 3.1, 5.2, "x", NAVYSIDE, LTMETAL, 27.5)
    s.win("f", -11, -7.5, 8, 11.5, w=1.8, panes=2)
    s.win("b", -10, -5, 5, 10, w=2.0, panes=2)
    s.door("f", -4.5)
    s.wing(-55.5, -182.0, 9.2, 15.6, 3.2, 6.2, "z", NAVYSIDE, LTMETAL, 27.5)
    s.win("f", -2.0, 2.0, w=2.4, y=(0.6, 2.4), panes=2)
    s.win("b", 0.0, w=4.0, y=(0.4, 2.4), panes=3)
    s.chimney(-3.6, -3.2, 6.6, STONE, 0.4)
    return s


def b158():
    s = Site(-3, -177)
    # hangar hall with a gabled north-east front (two tall white leaves), a block behind it, and the low garage wing
    s.wing(-7.9, -171.6, 13.2, 13.0, 3.9, 5.7, "z", WHITEMETAL, BROWNROOF, 68.0)
    s.hangar_door("f", 0.6, 9.6, 3.6, WHITE, 2)
    s.win("l", -3.6, 0.0, 3.6, w=1.2, y=(1.0, 2.6))
    s.wing(-7.3, -182.0, 14.4, 11.2, 3.4, 5.3, "x", WHITEMETAL, BROWNROOF)
    s.win("b", -4, 0, 4)
    s.win("l", -2, 2)
    s.wing(5.5, -183.3, 10.4, 9.0, 2.7, 4.0, "x", WHITE, BROWNROOF)
    s.garage("f", 0.6, 5.0, 2.3, RUST)
    s.door("b", 2)
    return s


def b157():
    s = Site(23, -184)
    # cream bungalow, brown roof, a cross gable with a wide window at its west end
    s.wing(22.8, -183.3, 18.0, 9.0, 2.9, 4.8, "x", CREAM, BROWNROOF)
    s.win("f", 7.0, 3.8, 0.8, w=2.2, y=(1.3, 2.2), panes=2)
    s.door("f", -1.3, TIMBER)
    s.win("b", 6.5, w=2.4, panes=2)
    s.wing(18.3, -184.9, 8.6, 13.6, 2.95, 4.75, "z", CREAM, BROWNROOF)
    s.win("f", -0.6, w=4.2, y=(0.7, 2.3), panes=4)
    s.win("b", 0, w=3, y=(0.5, 2.3), panes=2)
    return s


def b156():
    s = Site(66, -204)
    # brick house: two-storey gable front, low wings either side, double garage on the east
    s.wing(60.8, -204.4, 11.4, 13.4, 5.3, 8.0, "z", BRICK, BROWNROOF)
    s.win("f", -3.6, 0.0, 3.6, w=2.2, y=(3.9, 5.0), panes=2)
    s.win("f", -0.6, w=3.4, y=(0.8, 2.3), panes=3)
    s.win("b", -3, 3, w=2.2, y=(3.9, 5.0), panes=2)
    s.wing(52.9, -205.2, 4.4, 11.0, 2.8, 4.0, "x", BRICK, BROWNROOF)
    s.win("f", -0.2, w=2.2, y=(0.8, 2.2), panes=2)
    s.wing(73.1, -203.5, 13.4, 10.0, 2.8, 5.1, "x", BRICK, BROWNROOF)
    s.garage("f", 4.9, 2.8)
    s.garage("f", 1.6, 2.8)
    s.win("f", -2.3, w=2.0, panes=2)
    s.door("f", -4.9)
    s.win("b", -3, 0, 3)
    s.box(52.4, -214.0, 7.4, 7.0, 3.2, BRICK, BROWNROOF)
    s.win("l", -1.8, 1.8, w=2.4, panes=2)
    s.win("b", 0, w=5, y=(0.6, 2.4), panes=4)
    return s


def b155():
    s = Site(90.6, -217.1)
    s.wing(90.6, -217.1, 14.2, 13.0, 3.7, 5.4, "z", DKSHINGLE, LTMETAL)
    s.hangar_door("f", 0, 11.6, 3.3, WHITE, 4)
    s.door("r", -4)
    return s


def b154():
    s = Site(139, -187)
    # two storeys, cream stucco with dark timbers, brown mansard-like roof, steep gable over the entry
    s.wing(139.1, -186.0, 15.2, 11.2, 5.4, 6.8, "x", CREAM, BROWNROOF, -5.0, ov=0.6)
    for a in (-7.4, -4.4, -1.8, 2.0, 4.6, 7.4):
        s.m.panel(s.side("f"), a - 0.1, a + 0.1, 2.9, 5.3, 0.06, TIMBER)
    s.m.panel(s.side("f"), -7.6, 7.6, 2.65, 2.95, 0.5, BROWNROOF)
    s.win("f", -6.0, -3.2, 3.2, 6.0, w=1.3, y=(3.8, 5.0), frame=TIMBER)
    s.garage("f", 4.6, 4.8, 2.3)
    s.win("f", -4.6, w=3.4, y=(0.8, 2.2), frame=TIMBER, panes=2)
    a_frame(s, 0.0, 3.2, 6.2, CREAM, TIMBER)
    s.win("b", -5, 0, 5, y=(3.8, 5.0))
    s.win("b", -4.5, 4.5, w=2.2, panes=2)
    s.box(141.0, -194.5, 5.6, 5.6, 2.7, CREAM, BROWNROOF, -5.0)
    s.win("b", 0, w=4.4, y=(0.6, 2.3), frame=TIMBER, panes=3)
    return s


def b061():
    """The double garage beside house 61: newer than the imagery and OSM, so placed from two Street View frames (+-3 m)."""
    s = Site(154.5, -166.0)
    s.wing(154.5, -166.0, 12.0, 10.0, 3.2, 5.0, "z", WHITE, BROWNROOF, 300.0)
    s.garage("f", 3.4, 2.9, 2.5)
    s.garage("f", -2.2, 4.8, 2.5)
    for a in (-3.0, 0.0, 3.0):
        s.m.panel(s.side("f"), a - 0.09, a + 0.09, 3.1, 4.9 - abs(a) * 0.3, 0.05, BLACK)
    return s


def b153():
    s = Site(209, -203.5)
    # white bungalow with a separate garage, grey shingles
    s.wing(205.0, -203.4, 13.8, 10.2, 2.9, 4.6, "x", WHITE, DKSHINGLE)
    s.win("f", 5.0, 2.6, w=1.7, y=(0.8, 2.2), panes=2)
    s.win("f", -2.4, -5.0, w=1.6, y=(1.2, 2.1), panes=2)
    s.door("f", 0.3)
    s.win("b", -4, 4, w=2.2, panes=2)
    s.wing(217.6, -203.8, 8.2, 9.8, 2.7, 4.0, "x", WHITE, DKSHINGLE)
    s.garage("f", 0, 4.9)
    return s


def b150():
    s = Site(271, -185)
    s.wing(270.8, -185.6, 18.6, 10.4, 3.4, 5.3, "x", TANSIDE, DKSHINGLE)
    s.win("f", 7, 3.6, w=1.8, panes=2)
    s.door("f", 1.0)
    s.win("l", -2.5, 2.5)
    s.wing(275.4, -188.6, 10.0, 16.6, 3.42, 5.25, "z", TANSIDE, DKSHINGLE)
    s.win("b", -2.5, 2.5, w=2.2, panes=2)
    s.wing(266.0, -177.6, 8.8, 8.0, 3.0, 3.9, "z", TANSIDE, DKSHINGLE)
    s.garage("r", 0.4, 4.9)
    s.win("f", 0, w=2.4, panes=2)
    return s


def b149():
    s = Site(271.5, -213.6)
    s.wing(271.5, -213.6, 19.4, 13.4, 4.8, 6.8, "x", TANSIDE, DKSHINGLE)
    s.hangar_door("r", 0, 11.6, 4.0, WHITE, 4, 0.8)
    s.win("b", -6, 0, 6)
    s.wing(258.9, -207.7, 5.6, 6.6, 2.5, 3.2, "x", TANSIDE, DKSHINGLE)
    s.door("f", 0)
    return s


def b148():
    s = Site(224.7, -257)
    s.wing(224.7, -255.6, 14.4, 12.5, 3.7, 5.2, "z", WHITEMETAL, LTMETAL, 1.0)
    s.hangar_door("f", 0, 12.2, 3.4, WHITE, 6, 3.2)
    s.door("r", 2)
    s.box(224.3, -263.7, 10.2, 3.6, 2.5, WHITEMETAL, LTMETAL, 1.0)
    return s


def b151():
    s = Site(210.8, -282.5)
    s.wing(210.8, -282.5, 13.8, 13.0, 3.6, 5.9, "z", WHITEMETAL, LTMETAL, 1.5)
    s.hangar_door("f", 0, 11.8, 3.3, WHITE, 6, 3.0)
    s.door("l", 3)
    return s


def b145():
    s = Site(344, -203)
    s.wing(340.1, -203.4, 14.8, 10.2, 2.8, 4.5, "x", TEAL, DKSHINGLE)
    s.win("f", -5, w=2.2, panes=2)
    s.win("l", 0, w=2.0, panes=2)
    s.wing(343.0, -207.0, 8.8, 13.2, 2.85, 4.4, "z", TEAL, DKSHINGLE)
    s.win("b", 0, w=3.0, panes=3)
    s.wing(348.5, -197.8, 14.0, 8.4, 2.7, 4.1, "x", TEAL, DKSHINGLE)
    s.garage("f", -2.2, 4.9)
    s.win("f", 4, w=2.0, panes=2)
    s.door("f", 1.6)
    return s


def b144():
    s = Site(320.6, -243.3)
    s.wing(320.6, -243.3, 21.6, 16.2, 3.8, 6.2, "x", WHITEMETAL, LTMETAL)
    s.hangar_door("r", 0, 12.6, 3.7, WHITE, 6, 3.0)
    s.door("f", 6)
    return s


def b141():
    s = Site(404, -189)
    # navy siding with a stone base, two garage doors in the low east wing, steep gable over the entry
    s.wing(402.3, -188.3, 15.2, 11.4, 5.0, 7.0, "x", NAVYSIDE, DKSHINGLE)
    s.m.panel(s.side("f"), -7.6, 7.6, 2.55, 2.85, 0.6, DKSHINGLE)
    s.win("f", -6.0, -3.3, 2.6, 5.4, w=1.3, y=(3.5, 4.6), panes=2)
    s.win("f", -4.7, w=3.4, y=(0.9, 2.2), panes=3)
    s.m.panel(s.side("f"), -7.55, -2.0, 0.0, 0.7, 0.07, STONE)
    a_frame(s, -0.6, 2.8, 5.2, NAVYSIDE, WHITE)
    s.garage("f", 4.9, 3.0, 2.2)
    s.win("b", -4, 0, 4, y=(3.5, 4.6), panes=2)
    s.box(404.1, -195.8, 9.6, 3.8, 2.6, NAVYSIDE, DKSHINGLE)
    s.win("b", -2.5, 2.5, w=2.4, panes=2)
    s.wing(412.0, -187.0, 4.2, 8.8, 2.8, 4.4, "x", NAVYSIDE, DKSHINGLE)
    s.garage("f", 0.1, 3.0, 2.2)
    return s


def b143():
    s = Site(386.5, -242)
    s.wing(386.6, -238.6, 16.5, 15.0, 3.8, 5.8, "x", WHITEMETAL, LTMETAL, 1.0)
    s.hangar_door("r", 0, 12.0, 3.5, WHITE, 6, 2.6)
    s.door("f", 5)
    s.wing(385.7, -253.9, 15.4, 7.0, 4.3, 5.2, "x", WHITEMETAL, LTMETAL, 1.0)
    s.garage("r", 0, 4.4, 3.4)
    return s


def b140():
    s = Site(446.6, -232.8)
    s.wing(446.6, -232.8, 9.9, 12.8, 3.1, 4.3, "x", BEIGE, DKSHINGLE)
    s.garage("r", 2.9, 4.6, 2.4)
    s.garage("r", -3.0, 4.6, 2.4)
    return s


def b139():
    s = Site(470, -262)
    # beige brick, dark arched openings below, grey low-pitched roof; pale-roofed wing at the back
    s.wing(470.7, -263.2, 23.6, 10.5, 4.6, 5.9, "x", BEIGE, DKSHINGLE, -30.0)
    s.win("f", -9.5, -5.5, -1.5, 2.5, 6.5, 10.0, w=1.9, y=(3.0, 4.1), panes=2)
    for a in (-8.5, -5.2, -1.9, 1.4):
        s.m.panel(s.side("f"), a - 1.1, a + 1.1, 0.0, 2.1, 0.05, gp.DARK)
    s.garage("f", 7.5, 5.0, 2.2)
    s.win("b", 8, 4, w=2.4, y=(3.0, 4.2), panes=2)
    s.box(467.2, -274.4, 9.0, 8.6, 3.0, BEIGE, WHITEMETAL, -30.0)
    s.win("b", 0, w=6, y=(0.7, 2.4), panes=4)
    return s


def b146():
    s = Site(427, -66)
    # off-white stucco, nearly flat brown roof with a deep dark fascia
    s.wing(428.6, -68.4, 13.8, 15.5, 3.2, 4.0, "x", CREAM, DKSHINGLE, -29.5, ov=0.7)
    s.win("b", -3.5, 0.0, w=1.6, y=(1.3, 2.2), panes=2)
    s.door("b", 2.4)
    s.win("b", 4.6, w=1.8, panes=2)
    s.win("r", -4, 0, 4)
    s.wing(419.8, -59.8, 8.8, 9.0, 3.1, 3.6, "x", CREAM, DKSHINGLE, -29.5, ov=0.5)
    s.garage("l", 0, 4.9)
    return s


def b147():
    s = Site(401.6, -30.4)
    # big white hangar, black door in its south-west gable, concrete apron in front
    s.wing(401.6, -30.4, 20.3, 13.9, 4.1, 5.9, "z", WHITEMETAL, BROWNROOF, 240.0)
    s.hangar_door("f", 0, 14.6, 3.8, BLACK, 5, 0.6)
    s.door("l", 3)
    s.m.box(-7.6, 7.6, -0.6, 0.05, s.d + 0.02, s.d + 6.2, CONCRETE)
    return s


def b137():
    s = Site(478, -307)
    s.wing(487.9, -306.2, 7.9, 13.8, 4.4, 5.3, "z", WHITEMETAL, LTMETAL)
    s.garage("f", 0, 4.6, 3.4)
    s.wing(468.1, -309.3, 13.2, 6.8, 3.2, 4.0, "x", WHITEMETAL, LTMETAL)
    s.garage("r", 0, 3.6, 2.6)
    return s


def b900():
    """Two white sheds behind number 61, not in OSM; from the imagery and the LiDAR."""
    s = Site(155, -293)
    s.wing(149.2, -294.2, 7.4, 10.4, 2.7, 3.1, "x", WHITEMETAL, LTMETAL)
    s.garage("f", 0, 3.0, 2.2)
    s.wing(159.4, -293.0, 5.4, 8.0, 3.0, 3.5, "x", WHITEMETAL, LTMETAL)
    s.door("f", 0)
    return s


def b901():
    """The yard behind numbers 73 and 79: a white shed and a red shipping container, not in OSM."""
    s = Site(25, -304)
    s.wing(35.2, -304.0, 6.6, 7.2, 2.7, 3.2, "z", WHITEMETAL, LTMETAL)
    s.garage("l", 0, 3.0, 2.2)
    s.box(14.2, -305.0, 2.6, 7.0, 2.5, CONTAINER, CONTAINER)
    return s


BUILDERS = {
    "b160": (b160, "house, white, two storeys"),
    "b159": (b159, "house, dark siding, pale metal roof"),
    "b158": (b158, "hangar and garage"),
    "b157": (b157, "house, cream bungalow"),
    "b156": (b156, "house, brick"),
    "b155": (b155, "hangar"),
    "b154": (b154, "house, stucco and timber"),
    "b061": (b061, "double garage"),
    "b153": (b153, "house and garage, white bungalow"),
    "b150": (b150, "house, tan"),
    "b149": (b149, "hangar, tan"),
    "b148": (b148, "hangar, white"),
    "b151": (b151, "hangar, white"),
    "b145": (b145, "house, grey-green"),
    "b144": (b144, "hangar, white"),
    "b141": (b141, "house, navy"),
    "b143": (b143, "hangar and shed, white"),
    "b140": (b140, "garage under the trees"),
    "b139": (b139, "house, beige brick"),
    "b146": (b146, "house, off-white, north of the lane"),
    "b147": (b147, "hangar, white with a black door, north of the lane"),
    "b137": (b137, "sheds, south-east corner"),
    "b900": (b900, "sheds, south fence"),
    "b901": (b901, "yard, south fence"),
}


def sites():
    """(key, title, Site) for every building model."""
    return [(k, t, f()) for k, (f, t) in BUILDERS.items()]


def outline(rect, pad):
    """Corners of a wing's footprint, pad metres larger, local frame."""
    x, y, w, d, hdg = rect
    c, s = math.cos(math.radians(hdg)), math.sin(math.radians(hdg))
    w, d = w / 2 + pad, d / 2 + pad
    return [
        (x + a * c + b * s, y - a * s + b * c)
        for a, b in ((-w, -d), (w, -d), (w, d), (-w, d))
    ]


def main():
    write_palette()
    n = 0
    for key, _title, s in sites():
        s.m.save(f"cee6_{key}")
        n += len(s.m.pos)
    print(len(BUILDERS), "building models,", n, "vertices")


if __name__ == "__main__":
    main()
