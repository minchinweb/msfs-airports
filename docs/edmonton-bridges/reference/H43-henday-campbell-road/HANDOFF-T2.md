# H43 North Henday / Campbell Road: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h43.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h43_henday_campbell_road` (7,964 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6310, -113.5710, datum 682.00 m. The package builds (exit 0). **Not seen in the sim.**

Two crossings in one model. Campbell Road over the Henday: one structure (2011) for both carriageways and a path, drawn as three decks. The Henday over 142 Street and CN: two decks, about 800 m to the northeast.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| N | 85089-1 | Northbound | 54, 51.2 | -6.2 to 11.1 | 6.0 / none |
| S | 85089-1 | Southbound | 51.7, 54.5 | -7.4 to 10.2 | 6.2 / none |
| PATH | 85089-1 | Path | 53.9, 51.1 | -1.9 to 0.9 | 6.5 / none |
| E | 85090-2 | Eastbound | 49, 49 | -9.8 to 6.2 | 8.5 / none |
| W | 85090-1 | Westbound | 49, 49 | -6.2 to 7.3 | 8.7 / none |

- 142 Street and CN pass under different spans of the Henday decks.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The gap between the Campbell Road carriageways on the approaches, and the CN line under the Henday decks.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h43`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H43-henday-campbell-road` and then `python scenery-edmonton-bridges/tools/site_h43.py --sample`.
