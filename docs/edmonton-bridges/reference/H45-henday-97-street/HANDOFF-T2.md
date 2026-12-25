# H45 Henday / 97 Street: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h45.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h45_henday_97_street` (4,909 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6469, -113.4914, datum 683.00 m. The package builds (exit 0). **Not seen in the sim.**

97 Street (Highway 28) over both Henday carriageways, with the southeast ramp on its own bridge beside it. Two structures (2011), drawn as three decks.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| S | 85093-1 | Southbound | 46.86, 47.06 | -6.0 to 5.9 | 6.1 / none |
| N | 85093-1 | Northbound | 47.1, 46.9 | -11.0 to 4.5 | 6.1 / none |
| SE | 85093-2 | Southeast ramp | 45.4, 46.8 | -5.2 to 4.1 | 6.0 / none |

- The southeast ramp is drawn for 120 m past its bridge. The rest of its loop runs at ground level.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- Where the southeast ramp stops and the sim's own road takes over.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h45`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H45-henday-97-street` and then `python scenery-edmonton-bridges/tools/site_h45.py --sample`.
