# H31 Henday / Terwillegar Drive: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h31.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h31_henday_terwillegar_drive` (LOD vertices 9288 / 2500 / 948), placed at 53.4442, -113.6002, datum 683.00 m. **Not compiled into the package and not seen in the sim.**

Terwillegar Drive over Henday Drive. One structure carries both directions.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 85015-1 | 46, 46 | -5.16 to 5.63 | 0.07 |
| W | 85015-1 | 46, 46 | -5.41 to 5.63 | 0.07 |

- OSM counts four lanes each way, with the turning lanes. The 23 m deck holds six and a painted median, and the model draws three each way.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h31` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H31-henday-terwillegar-drive` and then `python scenery-edmonton-bridges/tools/site_h31.py --sample`.
