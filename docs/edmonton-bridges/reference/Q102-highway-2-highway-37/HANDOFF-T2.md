# Q102 Highway 2 / Highway 37: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_q102.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q102_highway_2_highway_37` (2,820 polygons, 1 chunk, last LOD 948 vertices), placed at 53.7162, -113.6400, datum 690.00 m. The package builds (exit 0). **Not seen in the sim.**

Highway 37 over both Highway 2 carriageways, north of St. Albert. One steel structure (1984), drawn as two decks side by side.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| E | 79464-1 | Eastbound | 38.5, 38.5 | -3.9 to 3.6 | 5.7 / 5.93 |
| W | 79464-1 | Westbound | 38.4, 38.4 | -3.3 to 4.2 | 5.7 / 5.93 |

- The inventory had this at 53.7159, -113.5533. That point is the Sturgeon River bridge 5.7 km to the east, now Q346.
- The City aerial is blank here. Esri imagery sits 1 to 2 m off the LiDAR; edges follow the LiDAR.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from Esri World Imagery; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** The painted median crosses the deck at a slight angle in the model; the real line between the directions was not clear in the imagery. Girder count and depth, column count and size, 4:1 grass slopes.

## Sim checks for William

- The yellow lines and the median on the deck.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py q102`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q102-highway-2-highway-37` and then `python scenery-edmonton-bridges/tools/site_q102.py --sample`.
