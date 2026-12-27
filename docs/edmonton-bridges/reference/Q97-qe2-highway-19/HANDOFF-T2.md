# Q97 QE2 / Highway 19: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q97.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q97_qe2_highway_19` (LOD vertices 14748 / 2500 / 948), placed at 53.3379, -113.5489, datum 713.00 m. **Not compiled into the package and not seen in the sim.**

Highway 19 over the QE2 (Highway 2) at Nisku, north of Edmonton International: one four-span steel girder structure (1978) with a carriageway each way.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| W | 76845-1 | 45.3, 45, 45, 45.3 | -5.3 to 5.25 | 0.0 |
| E | 76845-1 | 45.3, 45, 45, 45.3 | -4.59 to 5.25 | 0.0 |

- One lane each way with wide shoulders, as in the 2019 aerial.
- The piers are drawn as two heavy columns; the photos show one broad pier with a cap.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).

## Sim checks for William

- Highway 19 meets its deck without a step.
- The pier shape.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q97` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q97-qe2-highway-19` and then `python scenery-edmonton-bridges/tools/site_q97.py --sample`.
