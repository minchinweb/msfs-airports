# H46 Henday / 66 Street: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h46.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h46_henday_66_street` (5,154 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6464, -113.4390, datum 678.00 m. The package builds (exit 0). **Not seen in the sim.**

66 Street over both Henday carriageways and two ramps. One steel structure (2011) for both carriageways and a path on the west side, drawn as three decks side by side.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| S | 85095-1 | Southbound | 62, 62 | -15.2 to 5.8 | 5.7 / none |
| N | 85095-1 | Northbound | 62.2, 62.2 | -11.6 to 2.8 | 5.8 / none |
| PATH | 85095-1 | Path | 61.8, 61.8 | -2.4 to 0.6 | 6.0 / none |

- OSM draws the path along its railing, so its levels are read 0.9 m to the side.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** The bend in the median is drawn straight. Weathering steel. Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The steel colour, and the approach tapers.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h46`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H46-henday-66-street` and then `python scenery-edmonton-bridges/tools/site_h46.py --sample`.
