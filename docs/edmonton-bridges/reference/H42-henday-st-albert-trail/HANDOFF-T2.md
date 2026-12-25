# H42 Henday / St. Albert Trail: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h42.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h42_henday_st_albert_trail` (4,580 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6170, -113.6006, datum 679.00 m. The package builds (exit 0). **Not seen in the sim.**

St. Albert Trail (Mark Messier Trail, Highway 2) over both Henday carriageways. One structure (2011) for both carriageways and a path on the east side, drawn as three decks side by side.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| N | 85088-1 | Northbound | 48, 48 | -14.4 to 4.9 | 6.1 / none |
| S | 85088-1 | Southbound | 48, 48.2 | -10.5 to 9.7 | 5.9 / none |
| PATH | 85088-1 | Path | 48.4, 48 | -1.8 to 1.8 | 6.4 / none |

- Alberta lists the girders as CXP. They are drawn like the NU girders of the other sites.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The path, which stands about 0.4 m above the road, and the approach tapers.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h42`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H42-henday-st-albert-trail` and then `python scenery-edmonton-bridges/tools/site_h42.py --sample`.
