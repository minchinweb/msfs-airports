# H281 Henday / 34 Avenue: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h281.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h281_henday_34_avenue` (1,908 polygons, 1 chunk, last LOD 948 vertices), placed at 53.4652, -113.3441, datum 727.00 m. The package builds (exit 0). **Not seen in the sim.**

34 Avenue over both Henday carriageways, between Highway 14 (H54) and Whitemud Drive (H53). One structure (2007) carrying two lanes and a walk on the north side.

| Deck | Alberta | Carries | Spans (m, along travel) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- | --- |
| A34 | 85072-1 | 34 Avenue and the walk | 44.9, 40.2 | square | -4.2 to 10.0 at the west end, -3.7 to 10.5 at the east | 6.3 / none published |

- Abutments are set midway between the retaining walls seen on the 2019 aerial.
- The two lamps on the north edge are at the stations seen on the aerial.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; retaining walls, joints, skews and lane lines from the 2019 aerial; spans, girder type and widths from the Alberta export. Median deck tops are within 0.18 m of the DSM, and every road meets its deck without a step.

**Assumed:** The longer span is put at the west end; the median pier fits either way. Girder count, girder depth (span / 20 for concrete, / 22 for steel, capped by the clearance), column count and size, 4:1 grass slopes.

## Sim checks for William

- Clear road under the deck, and whether the sim draws its own 34 Avenue deck.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h281`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H281-henday-34-avenue` and then `python scenery-edmonton-bridges/tools/site_h281.py --sample`.
