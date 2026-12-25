# H47 Henday / Manning Drive: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h47.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h47_henday_manning_drive` (14,360 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6345, -113.3943, datum 660.00 m. The package builds (exit 0). **Not seen in the sim.**

The Henday and Manning Drive (Highway 15) interchange. Seven structures: four from 2011 and the south-to-east ramp from 2016. `H47-henday-cn-victoria-trail` is the other half of the box.

| Deck | Alberta | Carries | Spans (m, along travel) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- | --- |
| N | 85097-1 | Manning Drive NB over the Henday | 41.2, 60.8 | 9 deg | -7.5 to 6.8 | 6.4 / none |
| S | 85097-2 | Manning Drive SB over the Henday | 60.8, 41.2 | 9 deg | -7.2 to 7.1 | 6.0 / none |
| EN1 | 85097-6 | EN ramp over Manning Drive | 62.8 | 6 deg | -6.4 to 8.3 | 6.0 / none |
| EN2 | 85097-7 | EN ramp over the Henday | 45.8, 63.3 | 22 deg | -5.0 to 9.8 | 6.1 / none |
| SE1 | 85097-3 | SE ramp over the Henday | 60.8, 42.4 | 6 deg | -6.5 to 8.5 | 7.7 / 7.6 |
| SE2 | 85097-4 | SE ramp over the EN ramp | 48, 48.4 | 3 deg | -6.1 to 9.1 | 8.4 / 6.1 |
| SE3 | 85097-5 | SE ramp over Manning Drive | 35, 31.2 | 6 deg | -5.3 to 9.4 | 8.7 / 8.2 |

- **SE2 stands on a straddle beam.** The EN ramp passes under it at a sharp angle, so the pier is a 31 m beam that runs past both deck edges to a column on each side. The 2018 LiDAR gives its ends and its top (681.6 m on the east, 680.4 m on the west, near deck level).
- On N, S, EN2, SE1 and SE2 a lamp stands over the pier on the aerial, which confirms the span order.
- Slopes stop at the EN ramp and the Henday (`KEEP_CLEAR`), where the retaining walls stand.
- Skews follow the joints on the aerial. Alberta gives 15 degrees for N and S, 8 for SE2 and 11 for SE3.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; retaining walls, joints, skews and lane lines from the 2019 aerial; spans, girder type and widths from the Alberta export. Median deck tops are within 0.18 m of the DSM, and every road meets its deck without a step.

**Assumed:** Weathering steel on the WG decks. Depth and columns of the straddle beam. **One skew per deck:** the two ends of EN2 (about 33 and 11 degrees), SE1 and SE2 differ on the aerial, so their corners are up to about 2 m out. Girder count, girder depth (span / 20 for concrete, / 22 for steel, capped by the clearance), column count and size, 4:1 grass slopes.

## Sim checks for William

- SE2, its straddle beam and the EN ramp under it.
- The short stretches of Manning Drive drawn between EN1, SE3 and the south end.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h47`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H47-henday-manning-drive` and then `python scenery-edmonton-bridges/tools/site_h47.py --sample`.
