# Q99 QE2 / 41 Avenue SW: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q99.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q99_qe2_41_avenue_sw` (LOD vertices 47032 / 10000 / 2500 / 948), placed at 53.3964, -113.5102, datum 686.00 m. **Not compiled into the package and not seen in the sim.**

41 Avenue SW over the QE2 (Highway 2) in south Edmonton (2015): a skewed four-span bridge over the highway, a bridge and a two-span ramp bridge over the CPKC railway to the east, and the Blackmud Creek bridge to the west.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 85160-1 | 61, 52, 52, 70 | -9.15 to 5.31 | 0.67 |
| W | 85160-1 | 70, 52, 52, 61 | -14.1 to 5.32 | 0.67 |
| ER | 85161-1 | 53 | -8.52 to 5.75 | 0.36 |
| WR | 85161-1 | 53 | -11.2 to 5.76 | 0.36 |
| RR | 85161-2 | 51.5, 37.685 | -5.27 to 5.09 | -0.38 |
| EC | 00984-2 | 48.5 | -10.05 to 6.7 | 0.0 |
| WC | 00984-2 | 48.5 | -21.47 to 6.7 | 0.0 |


**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- The three road bridges in a row along 41 Avenue: each end without a step.
- The ramp bridge over the railway.
- The creek below the west bridge.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q99` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q99-qe2-41-avenue-sw` and then `python scenery-edmonton-bridges/tools/site_q99.py --sample`.
