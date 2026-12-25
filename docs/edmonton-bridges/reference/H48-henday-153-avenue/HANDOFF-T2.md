# H48 Henday / 153 Avenue: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h48.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h48_henday_153_avenue` (4,343 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6172, -113.3593, datum 645.00 m. The package builds (exit 0). **Not seen in the sim.**

153 Avenue over both Henday carriageways, north of the river. One structure (2016), 35 m wide, for both carriageways and a path on the south side. It is drawn as three decks side by side.

| Deck | Alberta | Carries | Spans (m, along travel) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- | --- |
| EB | 85101-1 | Eastbound | 52, 47.5 | 21 deg | -6.9 to 7.8 | 6.1 / 5.7 |
| WB | 85101-1 | Westbound | 47.5, 52 | 21 deg | -7.4 to 7.9 | 5.8 / 5.7 |
| PATH | 85101-1 | South path | 52, 47.5 | 21 deg | -2.6 to 2.5 | 6.1 / 5.7 |

- The ramps are not drawn; the sim has them.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; retaining walls, joints, skews and lane lines from the 2019 aerial; spans, girder type and widths from the Alberta export. Median deck tops are within 0.18 m of the DSM, and every road meets its deck without a step.

**Assumed:** The longer span is at the west end. Girder count, girder depth (span / 20 for concrete, / 22 for steel, capped by the clearance), column count and size, 4:1 grass slopes.

## Sim checks for William

- Clear road under the deck, and the joins with the ramps at each end.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h48`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H48-henday-153-avenue` and then `python scenery-edmonton-bridges/tools/site_h48.py --sample`.
