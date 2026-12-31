"""Compare each model's roof heights with the LiDAR clips.

    py scenery-alberta-vfr/tools/buildings/check_lidar.py FOLDER

FOLDER holds NPZ clips (arrays dsm and dtm, 200 x 200 at 1 m, north row first), centred on the points below; they are not in the repo.
Prints the share of the model's plan that is within 3 m of the LiDAR, the best sideways shift, and the plan overlap above half height.
"""

import re
import sys

import gen_buildings as G
import numpy as np
from preview import load

CLIPS = dict(
    stantec_tower=("ice", 53.5454, -113.4955),
    jw_marriott=("ice", 53.5454, -113.4955),
    edmonton_tower=("ice", 53.5454, -113.4955),
    northbank_north=("t07", 53.555585, -113.471465),
    northbank_south=("t15", 53.555074, -113.472046),
    stony_plain_142=("t17", 53.543641, -113.565209),
    grain_terminal=("t18", 53.584505, -113.547973),
    capilano_6205=("t36", 53.540763, -113.428927),
    callingwood_north=("t39", 53.503545, -113.62356),
    callingwood_mid=("t46", 53.502851, -113.623493),
    callingwood_south=("t45", 53.502223, -113.623836),
    os_longman=("t40", 53.505824, -113.530418),
    meadowlark_north=("t41", 53.521307, -113.608183),
    meadowlark_south=("t47", 53.520813, -113.608192),
    refinery_units=("ref", 53.5317, -113.3648),
)


def top(key, dx, dz, n):
    """Model height on the clip's grid."""
    out = np.zeros((n, n))
    for pos, nrm, _uv, tri, _tex in load(key, True):
        for t in tri:
            if nrm[t[0]][1] < 0.5:
                continue
            X, Y = pos[t][:, 0] + dx + n / 2, n / 2 - (pos[t][:, 2] + dz)
            x0, x1, y0, y1 = (
                max(0, int(X.min())),
                min(n, int(X.max()) + 1),
                max(0, int(Y.min())),
                min(n, int(Y.max()) + 1),
            )
            gx, gy = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5)
            A = (X[1] - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (Y[1] - Y[0])
            if abs(A) < 1e-6 or not gx.size:
                continue
            a = ((gx - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (gy - Y[0])) / A
            b = ((X[1] - X[0]) * (gy - Y[0]) - (gx - X[0]) * (Y[1] - Y[0])) / A
            k = (a >= -1e-9) & (b >= -1e-9) & (a + b <= 1 + 1e-9)
            q = out[y0:y1, x0:x1]
            q[k] = np.maximum(q[k], pos[t[0]][1])
    return out


if __name__ == "__main__":
    xml = G.SCENERY.read_text(encoding="utf-8")
    for key, (clip, la, lo) in CLIPS.items():
        lat, lon = map(
            float,
            re.search(
                rf'\(edmbld_{key}\) -->\s*<SceneryObject lat="([\d.-]+)" lon="([\d.-]+)"',
                xml,
            ).groups(),
        )
        z = np.load(f"{sys.argv[1]}/{clip}.npz")
        h = np.nan_to_num(z["dsm"] - z["dtm"])
        m = top(
            key,
            (lon - lo) * 111320 * np.cos(np.radians(la)),
            (lat - la) * 111300,
            h.shape[0],
        )
        plan = m > 0
        half = min(m.max(), h[plan].max()) / 2
        A = m > half
        iou = {}
        for i in range(-4, 5):
            for j in range(-4, 5):
                s = np.roll(np.roll(h > half, i, 0), j, 1) & (
                    np.pad(plan, 6)[6:-6, 6:-6] | A | np.roll(plan, (i, j), (0, 1))
                )
                iou[i, j] = (s & A).sum() / (s | A).sum()
        b = max(iou, key=iou.get)
        print(
            f"{key:<20} within 3 m {np.mean(np.abs(m - h)[plan] < 3):4.0%}  overlap {iou[0, 0]:.2f}  best {iou[b]:.2f} at {-b[1]:+d} E {b[0]:+d} N  top {m.max():.0f} / LiDAR {np.percentile(h[plan], 99.5):.0f} m"
        )
