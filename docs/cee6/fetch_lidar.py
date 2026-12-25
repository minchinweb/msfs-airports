"""Clip NRCan's 2018 Edmonton LiDAR (HRDEM, 1 m; ground DTM and surface DSM) to the CEE6 field.
Run with a Python that has rasterio, numpy and pyproj:  python docs/cee6/fetch_lidar.py
Writes docs/cee6/lidar/{dtm,dsm}.tif (not committed).  Open Government Licence - Canada.
"""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import rasterio
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds

OUT = Path(__file__).resolve().parent / "lidar"
URL = "https://canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-lidar/NRCAN-Edmonton_2018-1m-%s.tif"
BOX = (-113.1710, 53.4665, -113.1400, 53.4755)


def clip(kind):
    with rasterio.open(URL % kind) as src:
        win = (
            from_bounds(*transform_bounds(4326, src.crs, *BOX), src.transform)
            .round_offsets()
            .round_lengths()
        )
        a = src.read(1, window=win)
        prof = dict(
            driver="GTiff",
            width=a.shape[1],
            height=a.shape[0],
            count=1,
            dtype=a.dtype,
            crs=src.crs,
            transform=src.window_transform(win),
            nodata=src.nodata,
            compress="deflate",
        )
    with rasterio.open(OUT / f"{kind}.tif", "w", **prof) as dst:
        dst.write(a, 1)
    return f"{kind} {a.shape}"


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(clip, ("dtm", "dsm")):
            print(r)
