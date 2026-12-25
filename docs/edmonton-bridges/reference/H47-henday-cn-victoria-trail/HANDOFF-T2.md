# H47 (east part) Henday over Victoria Trail and the CN lines: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h47e.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h47_henday_cn_victoria_trail` (9,607 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6272, -113.3752, datum 650.00 m. The package builds (exit 0). **Not seen in the sim.**

The Henday between 153 Avenue (H48) and Manning Drive. Eight structures (2016): two over 18 Street, where Victoria Trail and the Capital Line LRT are to be extended, two over the CN Vegreville line and four over the CN Coronado line. `H47-henday-manning-drive` is the other half of the box.

| Deck | Alberta | Carries | Spans (m, along travel) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- | --- |
| VN | 85099-1 | NB over 18 Street | 36, 52 | 41 deg | -10.9 to 7.3 | 8.7 / 8.4 |
| VS | 85099-2 | SB over 18 Street | 49, 36 | 37 deg | -9.2 to 9.0 | 8.7 / 8.4 |
| GN | 85100-1 | NB over CN Vegreville | 15 | square | -11.0 to 7.3 | 7.7 / none |
| GS, GR | 85100-2 | SB and the ramp lane over CN Vegreville | 15 | square | GS -5.6 to 7.3, GR -7.0 to 3.9 | 7.6 / none |
| CN | 85098-1 | NB over CN Coronado | 20 | 41 deg | -7.3 to 7.4 | 8.2 / none |
| CS | 85098-2 | SB over CN Coronado | 20.7 | 41 deg | -7.2 to 7.7 | 8.3 / none |
| CWN | 85098-3 | Ramp to Manning Drive over CN Coronado | 20.3 | 43 deg | -5.3 to 5.9 | 8.9 / none |
| CSE | 85098-4 | Ramp from Manning Drive over CN Coronado | 19.5 | 41 deg | -6.1 to 5.5 | 8.6 / none |

- Both Henday carriageways and both ramps are drawn between the bridges.
- 85100-2 is one structure, drawn as two decks that meet in the painted gore.
- Slopes stop at the CN track and at 18 Street (`KEEP_CLEAR`), where the retaining walls stand.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; retaining walls, joints, skews and lane lines from the 2019 aerial; spans, girder type and widths from the Alberta export. Median deck tops are within 0.18 m of the DSM, and every road meets its deck without a step.

**Assumed:** On 85099, the 36 m spans are put at the east end, over 18 Street. 7.0 m clearance is assumed over the railways. Girder count, girder depth (span / 20 for concrete, / 22 for steel, capped by the clearance), column count and size, 4:1 grass slopes.

## Sim checks for William

- Clear track under the six CN decks, which cross at 41 to 43 degrees.
- Whether the sim draws its own Henday surface and doubles up over this 1.7 km.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h47e`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H47-henday-cn-victoria-trail` and then `python scenery-edmonton-bridges/tools/site_h47e.py --sample`.
