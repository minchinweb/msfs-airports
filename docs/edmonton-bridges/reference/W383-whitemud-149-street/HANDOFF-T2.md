# W383 Whitemud / 149 Street ramp: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w383.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w383_whitemud_149_street` (LOD vertices 9944 / 2500 / 948), placed at 53.5123, -113.5792, datum 659.00 m. **Not compiled into the package and not seen in the sim.**

The ramp from 149 Street over Whitemud Drive, on a sharp skew.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 82070-1 | 14.7, 25.1, 25.6, 29.5, 14.7 | -6.55 to 3.12 | 0.0 |

- Alberta gives a 65 degree skew. The deck joints in the aerial are square to the ramp, so the model's are too.
- With Alberta's spans from the north joint, the second pier falls in the Whitemud median and the last one on the south joint, as in the aerial.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, piers square to the ramp on single columns.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w383` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W383-whitemud-149-street` and then `python scenery-edmonton-bridges/tools/site_w383.py --sample`.
