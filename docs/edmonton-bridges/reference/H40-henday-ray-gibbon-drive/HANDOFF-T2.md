# H40 Henday / Ray Gibbon Drive: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h40.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h40_henday_ray_gibbon_drive` (3,399 polygons, 1 chunk, last LOD 948 vertices), placed at 53.5914, -113.6462, datum 678.00 m. The package builds (exit 0). **Not seen in the sim.**

Ray Gibbon Drive (184 Street) over both Henday carriageways, between H39 and H41. One structure (2011) for both carriageways, drawn as two decks side by side.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| N | 85084-1 | Northbound | 48, 48.5 | -8.6 to 6.2 | see note / none |
| S | 85084-1 | Southbound | 48.6, 48.1 | -5.3 to 5.3 | 5.9 / none |

- "See note": the survey's bare ground under this deck is filled in from the slopes beside it, so the model's figure is not a real clearance.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** The two spans of the south half are the Alberta pair in reverse order. Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The approach tapers just past the deck ends: the real road flares wider there.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h40`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H40-henday-ray-gibbon-drive` and then `python scenery-edmonton-bridges/tools/site_h40.py --sample`.
