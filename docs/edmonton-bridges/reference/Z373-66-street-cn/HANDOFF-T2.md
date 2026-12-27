# Z373 CN over 66 Street: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z373.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z373_66_street_cn` (LOD vertices 3540 / 948), placed at 53.5835, -113.4429, datum 653.00 m. **Not compiled into the package and not seen in the sim.**

The CN railway over 66 Street: two single-track through plate girder bridges side by side (1912 and 1990).

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 82249-1 | 24.1 | -2.6 to 3.5 | 0.0 |
| S | 82249-2 | 24.0 | -3.35 to 2.75 | 0.0 |

- OSM maps both bridges at -113.4429. Alberta's points are 170 m east and 160 m south of there.
- No street photo was found.

**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export; side girders and levels read by hand (a train stood on the bridges in the LiDAR).

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, steel colour, girder depth below the track.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z373` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z373-66-street-cn` and then `python scenery-edmonton-bridges/tools/site_z373.py --sample`.
