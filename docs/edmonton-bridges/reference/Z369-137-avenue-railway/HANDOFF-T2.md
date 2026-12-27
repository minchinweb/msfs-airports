# Z369 137 Avenue over CN and LRT: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z369.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z369_137_avenue_railway` (LOD vertices 12232 / 2500 / 948), placed at 53.5978, -113.4179, datum 651.00 m. **Not compiled into the package and not seen in the sim.**

137 Avenue over the CN railway and the Capital Line: one wide three-span concrete structure (1983) for both directions, with footways.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 79482-1 | 18.5, 33, 16.5 | -12.3 to 6.72 | 0.318 |
| W | 79482-1 | 16.5, 33, 18.5 | -13.3 to 6.72 | 0.318 |

- The deck is set on the joints in the 2019 aerial.
- The footways stand outside the traffic barriers, under a curved fence that is not modelled. Deck edges: the LiDAR, and Alberta's gross width.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z369` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z369-137-avenue-railway` and then `python scenery-edmonton-bridges/tools/site_z369.py --sample`.
