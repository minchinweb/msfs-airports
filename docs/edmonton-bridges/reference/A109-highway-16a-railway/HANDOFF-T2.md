# A109 Highway 16A over CN: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_a109.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_a109_highway_16a_railway` (LOD vertices 9732 / 2500 / 948), placed at 53.5434, -113.8347, datum 700.00 m. **Not compiled into the package and not seen in the sim.**

Highway 16A over the CN railway east of Spruce Grove: twin three-span concrete bridges (1961) on a 45 degree skew.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| W | 75193-2 | 19.5, 19.5, 19.5 | -6.3 to 6.87 | 1.0 |
| E | 75193-1 | 19.5, 19.5, 19.5 | -7.57 to 5.68 | 1.0 |

- The City aerial does not reach this site.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; girder colour, piers and barriers from the Alberta type (precast concrete); no street photo shows the bridge from below.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py a109` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py A109-highway-16a-railway` and then `python scenery-edmonton-bridges/tools/site_a109.py --sample`.
