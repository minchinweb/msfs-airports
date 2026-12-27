# W392 Whitemud / 91 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w392.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w392_whitemud_91_street` (LOD vertices 9868 / 2500 / 948), placed at 53.4829, -113.4669, datum 672.00 m. **Not compiled into the package and not seen in the sim.**

91 Street over Whitemud Drive: two bridges, one for each direction.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 80781-2 | 35.5, 35.5 | -6.5 to 13.6 | -0.23 |
| N | 80781-1 | 33.9, 33.9 | -9.1 to 13.6 | -0.23 |

- The two structures meet under the turning lanes. Alberta's 20.1 m sets the southbound one; the northbound one takes the rest of the measured 43 m.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w392` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W392-whitemud-91-street` and then `python scenery-edmonton-bridges/tools/site_w392.py --sample`.
