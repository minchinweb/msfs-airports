# Q101 Calgary Trail / 23 Avenue: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q101.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q101_23_avenue` (LOD vertices 14812 / 2500 / 948), placed at 53.4539, -113.4921, datum 678.00 m. **Not compiled into the package and not seen in the sim.**

23 Avenue over Calgary Trail and Gateway Boulevard and over the CN railway beside them: a bridge for each direction over the road, and another for each over the tracks.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 85249-2 | 23.7, 22.7 | -9.86 to 12.91 | 0.0 |
| W | 85249-1 | 26.1, 22.7 | -12.94 to 9.79 | 0.0 |
| ER | 85249-4 | 22.5 | -15.9 to 9.34 | 0.0 |
| WR | 85249-3 | 22.5 | -14.95 to 8.25 | 0.0 |

- The road between the two bridges each way runs over the fill at the ramp junction.
- The railway decks are too short for a curve fit, so their level is read by hand off the LiDAR.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q101` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q101-23-avenue` and then `python scenery-edmonton-bridges/tools/site_q101.py --sample`.
