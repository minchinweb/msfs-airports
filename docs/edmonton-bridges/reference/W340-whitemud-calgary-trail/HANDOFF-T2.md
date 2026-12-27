# W340 Whitemud / Calgary Trail and Gateway Boulevard: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w340.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w340_whitemud_calgary_trail` (LOD vertices 13332 / 2500 / 948), placed at 53.4805, -113.4943, datum 663.00 m. **Not compiled into the package and not seen in the sim.**

Whitemud Drive's Calgary Trail interchange: Calgary Trail (southbound) and Gateway Boulevard (northbound), 230 m apart, each on its own bridge over Whitemud Drive.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 82060-1 | 30, 31.5 | -16.03 to 8.83 | -0.09 |
| N | 82061-1 | 34.5, 38.6 | -9.5 to 15.4 | 0.0 |

- The Gateway Boulevard deck edges and joints are read from the aerial; the ramp beside it confuses the LiDAR.
- Traffic fills the Calgary Trail deck in the LiDAR, so its level is read by hand from the lanes between vehicles.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w340` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W340-whitemud-calgary-trail` and then `python scenery-edmonton-bridges/tools/site_w340.py --sample`.
