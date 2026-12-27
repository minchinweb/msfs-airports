# Q396 Calgary Trail / 19 Avenue flyover: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q396.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q396_19_avenue_flyover` (LOD vertices 8584 / 2500 / 948), placed at 53.4497, -113.4927, datum 680.00 m. **Not compiled into the package and not seen in the sim.**

The 19 Avenue flyover: a two-lane ramp over Calgary Trail and Gateway Boulevard, 400 m south of 23 Avenue, on a sharp skew.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 85250-1 | 55, 53.3 | -8.1 to 5.99 | -1.643 |

- The ramp stands between retaining walls at both ends, drawn as near-vertical concrete sides. The bare-earth model leaves the ramp out, so its levels come from the first returns.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Both ends of the ramp: the real ones have vertical walls.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q396` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q396-19-avenue-flyover` and then `python scenery-edmonton-bridges/tools/site_q396.py --sample`.
