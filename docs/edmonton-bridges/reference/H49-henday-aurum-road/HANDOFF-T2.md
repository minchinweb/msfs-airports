# H49 Henday / Aurum Road (130 Avenue): Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h49.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h49_henday_aurum_road` (3,991 polygons, 1 chunk, last LOD 948 vertices), placed at 53.5872, -113.3453, datum 640.00 m. The package builds (exit 0). **Not seen in the sim.**

Aurum Road (130 Avenue) over both Henday carriageways, between H50 and the northeast river bridges (R319). One structure (2016), 33 m wide, for both carriageways and a path on the south side. It is drawn as three decks side by side.

| Deck | Alberta | Carries | Spans (m, along travel) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- | --- |
| WB | 85102-1 | Westbound | 44, 50 | 21 deg | -7.9 to 7.6 | 6.0 / 5.6 |
| EB | 85102-1 | Eastbound | 50, 44 | 21 deg | -4.2 to 6.4 | 6.4 / 5.6 |
| PATH | 85102-1 | South path | 44, 50 | 21 deg | -4.2 to 2.9 | 6.7 / 5.6 |

- The path fill stops 60 m east of the deck, before the off-ramp that the path crosses at grade.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; retaining walls, joints, skews and lane lines from the 2019 aerial; spans, girder type and widths from the Alberta export. Median deck tops are within 0.18 m of the DSM, and every road meets its deck without a step.

**Assumed:** The longer span is at the west end; a lamp on the north edge stands over that pier. Girder count, girder depth (span / 20 for concrete, / 22 for steel, capped by the clearance), column count and size, 4:1 grass slopes.

## Sim checks for William

- The east side, where Aurum Road and the path meet the ramps at grade.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h49`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H49-henday-aurum-road` and then `python scenery-edmonton-bridges/tools/site_h49.py --sample`.
