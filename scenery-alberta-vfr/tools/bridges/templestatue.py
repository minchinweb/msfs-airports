"""The gilded angel that tops both temples (B281, B283): a ball, a robed figure and a trumpet held out level, about 2.7 m in all."""

from bridgelib import *


def angel(b, u, v, y, top, face=1.0):
    """b: lowrise.Low; the ball stands at height y, the head reaches `top`; the trumpet points along +u (face 1) or -u (-1)."""
    h = top - y
    x, z = b.xz(u, v)
    b.m.mat = "glow_flood"
    cyl(b.m, x, z, 0.16 * h / 2.7, 0.16 * h / 2.7, y, y + 0.12 * h, MUSTARD, 6)
    y += 0.12 * h
    cyl(b.m, x, z, 0.30 * h / 2.7, 0.20 * h / 2.7, y, y + 0.62 * h, MUSTARD, 6)
    cyl(b.m, x, z, 0.12 * h / 2.7, 0.10 * h / 2.7, y + 0.62 * h, top, MUSTARD, 6)
    a, c = b.xz(u + face * 0.1, v), b.xz(u + face * 1.1 * h / 2.7, v)
    q = y + 0.72 * h
    beam(b.m, (a[0], q, a[1]), (c[0], q + 0.05 * h, c[1]), 0.09, 0.09, MUSTARD)
    b.m.mat = None
