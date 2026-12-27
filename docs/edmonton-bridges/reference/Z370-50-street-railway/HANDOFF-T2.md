# Z370 50 Street over CN and LRT: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z370.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_z370_50_street_railway` (LOD vertices 16000 / 2500 / 948), placed at 53.6001, -113.4144, datum 652.00 m. **Not compiled into the package and not seen in the sim.**

50 Street over the CN railway and the Capital Line: one wide four-span concrete structure (1983) for both directions, with footways.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| N | 79645-1 | 18, 29, 20, 16.5 | -12.3 to 6.61 | -0.403 |
| S | 79645-1 | 16.5, 20, 29, 18 | -10.7 to 6.61 | -0.403 |

- The deck is set on the joints in the 2019 aerial.
- The footways stand outside the traffic barriers, under a curved fence that is not modelled. Deck edges: the LiDAR, and Alberta's gross width.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z370` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z370-50-street-railway` and then `python scenery-edmonton-bridges/tools/site_z370.py --sample`.
