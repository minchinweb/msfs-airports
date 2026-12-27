# R298 Henday southwest river bridges: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r298.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_r298_henday_southwest_river` (LOD vertices 51640 / 10000 / 2500 / 948), placed at 53.4598, -113.6153, datum 621.50 m. **Not compiled into the package and not seen in the sim.**

The twin steel bridges of Highway 216 over the North Saskatchewan River in southwest Edmonton (2005). R298 is the eastbound bridge (Constable Travis Jordan) and R299 the westbound (Constable Brett Ryan); one model holds both. A path hangs under the eastbound bridge.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| EB | 85014-1 | 80, 100, 100, 80 | -7.3 to 7.5 | 0.0 |
| WB | 85014-2 | 80, 100, 100, 80 | -7.6 to 7.3 | 0.0 |

- The decks are 14.8 m and 14.9 m wide in the LiDAR and on the 2019 aerial. Alberta publishes 17.8 m; the measured width is used.
- The pier lines at Alberta's spans land on the piers in the aerial. The abutment joints are square to the road.
- OSM draws the path 5 to 6 m right of the eastbound line, where it would meet the pier columns. The model keeps that line at the banks and brings it between the columns over the river.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, weathering steel, lamps every 45 m on the outer barrier (seen in street photos, spacing not measured), the path's level (straight between its banks) and its line between the pier columns.

## Sim checks for William

- The path under the eastbound bridge: its height, its hangers and how it meets the banks.
- The colour of the girders (weathering steel assumed).
- The river surface at 621.5 m against the sim's water.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r298` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R298-henday-southwest-river` and then `python scenery-edmonton-bridges/tools/site_r298.py --sample`.
