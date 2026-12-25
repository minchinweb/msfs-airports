# H51 Henday / Baseline Road: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h51.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h51_henday_baseline_road` (8,819 polygons, 1 chunk, last LOD 948 vertices), placed at 53.5404, -113.3427, datum 685.00 m. The package builds (exit 0). **Not seen in the sim.**

Baseline Road (101 Avenue) over both Henday carriageways, with a ramp bridge on each side. Three structures (2016). The two carriageways share 77556-5, drawn as two decks that meet at the raised median.

| Deck | Alberta | Carries | Spans (m, along travel) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- | --- |
| WB, EB | 77556-5 | Baseline Road | 48.4, 48.2 | 7 deg | WB -11.2 to 6.6, EB -11.1 to 6.6 | 6.5 / 6.3 |
| WS | 77556-6 | West-to-south ramp | 48.8, 47.4 | 7 deg | -6.3 to 4.1 | 6.5 / 6.2 |
| EN | 77556-7 | East-to-north ramp | 47.9, 48.8 | 7 deg | -4.5 to 5.8 | 6.5 / 6.0 |

- The City 2019 aerial is blank here (county side), so the walls, skew and deck edges come from the 2018 LiDAR alone.
- Both loop ramps that the ramp bridges feed are drawn.

**Sourced:** plan from OSM; levels, deck edges, retaining walls and skew from the 2018 LiDAR; spans, girder type and widths from the Alberta export. Median deck tops are within 0.18 m of the DSM, and every road meets its deck without a step.

**Assumed:** All lane lines (three lanes each way from OSM). Girder count, girder depth (span / 20 for concrete, / 22 for steel, capped by the clearance), column count and size, 4:1 grass slopes.

## Sim checks for William

- The lane lines on Baseline Road, which had no aerial to check against.
- Clear road under all four decks.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h51`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H51-henday-baseline-road` and then `python scenery-edmonton-bridges/tools/site_h51.py --sample`.
