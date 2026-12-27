# H55 Henday / 17 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_h55.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h55_henday_17_street` (LOD vertices 9776 / 2500 / 948), placed at 53.4385, -113.3690, datum 727.00 m. **Not compiled into the package and not seen in the sim.**

17 Street over Henday Drive in the southeast.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 85070-1 | 52.81, 51.91 | -8.5 to 5.01 | -0.547 |
| N | 85070-1 | 51.91, 52.81 | -4.6 to 5.01 | -0.547 |

- The 2018 LiDAR and the 2019 aerial show only the original 12.2 m deck. A crane stands beside it in 2019, and 2023 street photos show one wider deck on a row of about eight columns. The model has both carriageways, as OSM draws them, and the path on the west side.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured), the widened east side: its edge (from the OSM lines), its level (that of the old deck) and its columns.

## Sim checks for William

- The northbound side: its edge, its level and its approaches. It is newer than the LiDAR.
- The path on the west side.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h55` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H55-henday-17-street` and then `python scenery-edmonton-bridges/tools/site_h55.py --sample`.
