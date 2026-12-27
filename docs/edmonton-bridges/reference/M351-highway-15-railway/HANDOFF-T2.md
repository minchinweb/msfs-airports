# M351 Highway 15 (Manning Drive) over CN: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_m351.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_m351_highway_15_railway` (LOD vertices 8916 / 2500 / 948), placed at 53.6529, -113.3809, datum 655.00 m. **Not compiled into the package and not seen in the sim.**

Highway 15 (Manning Drive) over the CN railway just outside the Henday: twin three-span concrete bridges (1971), skewed.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| E | 76805-1 | 16.8, 16.8, 16.8 | -7.49 to 6.93 | 0.62 |
| W | 76805-2 | 16.8, 16.8, 16.8 | -7.77 to 6.91 | 0.62 |

- The City aerial does not reach this site.
- No street photo was found.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py m351` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py M351-highway-15-railway` and then `python scenery-edmonton-bridges/tools/site_m351.py --sample`.
