# H348 Henday / 170 Street: Tier 2 handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_h348.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h348_henday_170_street` (3,214 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6089, -113.6150, datum 684.00 m. The package builds (exit 0). **Not seen in the sim.**

170 Street over both Henday carriageways, between H41 and H42. There are no ramps. One steel structure (2011) for the road and a path on the east side, drawn as two decks side by side.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| N | 85087-1 | Both directions | 62, 63 | -10.2 to 9.2 | 5.9 / none |
| PATH | 85087-1 | Path | 62.9, 63.9 | -2.0 to 0.5 | 6.5 / none |

- The skew, measured at about 42 degrees, agrees with the 41 that Alberta publishes.
- The path stands about 0.5 m above the road, as in the LiDAR.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** Weathering steel, and the order of the 62 and 63 m spans. Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The path, and the steel colour.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h348`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H348-henday-170-street` and then `python scenery-edmonton-bridges/tools/site_h348.py --sample`.
