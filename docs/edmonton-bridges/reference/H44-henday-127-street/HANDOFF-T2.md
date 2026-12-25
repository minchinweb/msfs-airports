# H44 Henday / 127 Street: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h44.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h44_henday_127_street` (4,457 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6391, -113.5453, datum 682.00 m. The package builds (exit 0). **Not seen in the sim.**

127 Street over both Henday carriageways. One structure (2011) for both carriageways and a path, drawn as three decks side by side.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| N | 85091-1 | Northbound | 52.87, 52.87 | -7.2 to 6.6 | 6.0 / none |
| S | 85091-1 | Southbound | 52.9, 52.9 | -7.8 to 6.1 | 6.0 / none |
| PATH | 85091-1 | Path | 53, 53 | -1.5 to 1.7 | 6.3 / none |

- The path widens toward its north end and is drawn as a straight taper.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The approach tapers and the path.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h44`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H44-henday-127-street` and then `python scenery-edmonton-bridges/tools/site_h44.py --sample`.
