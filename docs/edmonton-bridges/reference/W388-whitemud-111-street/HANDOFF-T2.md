# W388 Whitemud / 111 Street, with the Capital Line bridge (T129): Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w388.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w388_whitemud_111_street` (LOD vertices 15852 / 2500 / 948), placed at 53.4828, -113.5167, datum 664.00 m. **Not compiled into the package and not seen in the sim.**

111 Street over Whitemud Drive: a road bridge for each direction, and the Capital Line LRT bridge (T129) between them.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 82065-2 | 33, 33 | -12.47 to 8.76 | 0.235 |
| N | 82065-1 | 33, 33 | -12.93 to 8.22 | 0.29 |
| LRT | 82065-3 | 32.8, 32.8 | -3.2 to 8.8 | 0.29 |

- The LRT deck edges are Alberta's 12 m centred on the two tracks; catenary masts blur the LiDAR there. The overhead line is not modelled.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w388` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W388-whitemud-111-street` and then `python scenery-edmonton-bridges/tools/site_w388.py --sample`.
