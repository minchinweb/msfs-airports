# W341 Whitemud / 66 Street, with the Valley Line bridge (T128): Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w341.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w341_whitemud_66_street` (LOD vertices 15304 / 2500 / 948), placed at 53.4852, -113.4426, datum 686.00 m. **Not compiled into the package and not seen in the sim.**

66 Street (75 Street north of the interchange) over Whitemud Drive, with the Valley Line LRT bridge (T128) beside it on the west side.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 82069-1 | 33.4, 32.2 | -6.4 to 11.11 | 0.0 |
| N | 82069-1 | 33.4, 32.2 | -9.57 to 11.12 | 0.0 |
| LRT | T128 | 33.4, 32.2 | -2.9 to 8.1 | 0.0 |

- The Valley Line bridge was under construction in the 2019 aerial, which gives its deck edges and joints. The overhead line is not modelled.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, the LRT bridge (built after the LiDAR) at the level of the northbound road, with the road bridge's spans.

## Sim checks for William

- The LRT bridge: its level against the road bridge and the sim terrain at both ends.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w341` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W341-whitemud-66-street` and then `python scenery-edmonton-bridges/tools/site_w341.py --sample`.
