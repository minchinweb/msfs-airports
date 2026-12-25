# D114 Highway 28 / 195 Avenue: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_d114.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_d114_highway_28_195_avenue` (2,335 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6579, -113.4986, datum 685.00 m. The package builds (exit 0). **Not seen in the sim.**

195 Avenue over Highway 28 (97 Street), south of CYED. One structure (2011), skewed about 46 degrees, for the road and a path on the north side, drawn as two decks.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| E | 85103-1 | Both directions | 47.9, 52.9 | -6.4 to 4.5 | 6.0 / none |
| PATH | 85103-1 | Path | 52.7, 47.7 | -1.9 to 3.3 | 6.2 / none |

- The City aerial is blank here, so Esri imagery was used. It sits 1 to 2 m off the LiDAR; edges follow the LiDAR.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from Esri World Imagery; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** The skew, read from the imagery and the LiDAR; Alberta publishes none. Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The skewed deck ends.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py d114`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py D114-highway-28-195-avenue` and then `python scenery-edmonton-bridges/tools/site_d114.py --sample`.
