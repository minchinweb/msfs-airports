# H36 Henday / Whitemud west: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h36.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h36_henday_whitemud_west` (LOD vertices 21836 / 10000 / 2500 / 948), placed at 53.5141, -113.6585, datum 682.00 m. **Not compiled into the package and not seen in the sim.**

Henday Drive over Whitemud Drive at the west-side system interchange: the northbound bridge, the southbound bridge with its ramp on the same structure, the 2022 ramp bridge to the east, and the single-span ramp bridge at 87 Avenue (85007-8) to the north. The road bridges at 87 Avenue itself are H37, already built.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 85008-1 | 49, 46 | -10.6 to 7.05 | 0.0 |
| S | 85008-2 | 49, 46 | -6.6 to 6.9 | 0.0 |
| SR | 85008-2 | 49, 46 | -7.6 to 2.89 | 0.0 |
| NR | 85008-18 | 49, 46 | -4.15 to 4.15 | 0.0 |
| BR | 85007-8 | 25.211 | -5.47 to 10.04 | -0.485 |

- The southbound road and its ramp share one structure (85008-2), drawn as two decks that meet between the OSM lines.
- The 2022 ramp bridge (85008-18) is newer than the LiDAR and the aerial.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, the 2022 east ramp bridge (NR) at the level of the northbound deck (it is newer than the LiDAR), the southbound widening of the same year on its west side to Alberta's 24 m.

## Sim checks for William

- The 2022 ramp bridge: its level and approaches against the sim terrain.
- The ramp bridge at 87 Avenue: its skew and clearance.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h36` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H36-henday-whitemud-west` and then `python scenery-edmonton-bridges/tools/site_h36.py --sample`.
