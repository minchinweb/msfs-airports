# W339 Whitemud / Rainbow Valley: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w339.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w339_whitemud_rainbow_valley` (LOD vertices 29356 / 10000 / 2500 / 948), placed at 53.4827, -113.5547, datum 624.00 m. **Not compiled into the package and not seen in the sim.**

Whitemud Drive over Whitemud Creek and Rainbow Valley Road: a bridge for each direction, and the Rainbow Valley Road bridge over the creek.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 78818-2 | 42.7, 51.8, 51.8, 42.7 | -10.72 to 5.94 | 0.0 |
| W | 78818-1 | 42.7, 51.8, 51.8, 42.7 | -7.41 to 7.6 | 0.0 |
| RV | 00435-1 | 16.7, 16.8, 13.6 | -8.33 to 5.99 | 0.0 |

- The joints are square to the road, as in the aerial.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w339` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W339-whitemud-rainbow-valley` and then `python scenery-edmonton-bridges/tools/site_w339.py --sample`.
