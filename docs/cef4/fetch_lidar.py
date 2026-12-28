"""Clip NRCan's 2020 Calgary East LiDAR (HRDEM, 1 m; ground DTM) to the CEF4 field.
Run with a Python that has rasterio, numpy and pyproj:  python docs/cef4/fetch_lidar.py
Writes docs/cef4/lidar/dtm.tif (not committed).  Open Government Licence - Canada.
"""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import rasterio
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds

OUT = Path(__file__).resolve().parent / "lidar"
URL = "https://canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-lidar/NRCAN-Calgary_East_utm12_2020-1m-%s.tif"
BOX = (-113.952, 51.2505, -113.912, 51.2765)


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
        for r in ex.map(clip, ("dtm",)):
            print(r)
