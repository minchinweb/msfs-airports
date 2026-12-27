"""Highest ground near CEF4, for the approach minimums (AWS terrain tiles, about 48 m a pixel).  py -3.15 -I docs/cef4/check_terrain.py"""

from concurrent.futures import ThreadPoolExecutor
import io
import math
import urllib.request

from PIL import Image
import numpy as np

LA, LO = 51.263889, -113.934448
Z = 11
n = 2**Z
tx = lambda lo: (lo + 180) / 360 * n
ty = lambda la: (1 - math.asinh(math.tan(math.radians(la))) / math.pi) / 2 * n
x0, x1 = int(tx(LO - 0.5)), int(tx(LO + 0.5))
y0, y1 = int(ty(LA + 0.31)), int(ty(LA - 0.31))


def g(k):
    x, y = k
    r = urllib.request.urlopen(
        urllib.request.Request(
            f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png",
            headers={"User-Agent": "terrain-check/1.0"},
        ),
        timeout=30,
    ).read()
    a = np.asarray(Image.open(io.BytesIO(r)).convert("RGB")).astype(float)
    return k, a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


ks = [(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]
with ThreadPoolExecutor(8) as ex:
    T = dict(ex.map(g, ks))
M = np.vstack(
    [np.hstack([T[x, y] for x in range(x0, x1 + 1)]) for y in range(y0, y1 + 1)]
)
h, w = M.shape
X = (np.arange(w) + 0.5) / 256 + x0
Y = (np.arange(h) + 0.5) / 256 + y0
lon = X / n * 360 - 180
lat = np.degrees(np.arctan(np.sinh(math.pi * (1 - 2 * Y / n))))
E = (lon - LO) * 69798.7 / 1852
N = (lat - LA) * 111253.3 / 1852
EE, NN = np.meshgrid(E, N)
R = np.hypot(EE, NN)
for r in (1.7, 5, 10, 15):
    m = np.where(R <= r, M, -9)
    i = np.unravel_index(m.argmax(), m.shape)
    print(
        r,
        "NM max",
        round(M[i] / 0.3048),
        "ft at",
        round(EE[i], 1),
        "E",
        round(NN[i], 1),
        "N",
    )
q = np.radians(141.9)
for name, s in (("SE sector", 1), ("NW sector", -1)):
    al = (EE * np.sin(q) + NN * np.cos(q)) * s
    ac = EE * np.cos(q) - NN * np.sin(q)
    for lo, hi, wd in ((0, 6, 2), (0, 12, 8)):
        m = np.where((al >= lo) & (al <= hi) & (abs(ac) <= wd), M, -9)
        print(name, lo, hi, "+-", wd, round(m.max() / 0.3048), "ft")
