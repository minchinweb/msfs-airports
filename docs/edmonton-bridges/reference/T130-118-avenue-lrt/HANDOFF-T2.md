# T130 Capital Line and CN over 118 Avenue: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_t130.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_t130_118_avenue_lrt` (LOD vertices 8436 / 2500 / 948), placed at 53.5705, -113.4585, datum 652.00 m. **Not compiled into the package and not seen in the sim.**

The Capital Line LRT, a disused CN track and a service road over 118 Avenue, beside the Coliseum: a wide three-span concrete bridge.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| LRT | 77787-1 | 22.9, 22.9, 14.6 | -16.7 to 22.5 | -0.69 |

- One 39 m wide deck carries the two LRT tracks, a disused CN track and a service road. Alberta's record covers the CN part only. The Coliseum station's platform is drawn on the bridge only; its blue canopy and the overhead line are not modelled.

**Sourced:** plan from OSM; track level and deck edges from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps, one deck for all the tracks.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py t130` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py T130-118-avenue-lrt` and then `python scenery-edmonton-bridges/tools/site_t130.py --sample`.
