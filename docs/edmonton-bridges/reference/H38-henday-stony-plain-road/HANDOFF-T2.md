# H38 Henday / Stony Plain Road: Tier 2 handoff

Built 2026-12-23: `scenery-edmonton-bridges/tools/site_h38.py`, a configuration for `tools/interchange.py` plus the lane lines and west barriers. Model `br_h38_henday_stony_plain` (about 11,500 polygons, 1 chunk, last LOD 948 vertices), placed at 53.540, -113.659 with datum altitude 680.00 m. The package builds (exit 0). **Not seen in the sim.**

It replaces the model on the `bridges-refs` branch (2026-11-09), which drew the two loop lanes as separate decks, copied S2's spans to N1, and left the decks square and centred on their OSM lines.

## What is modelled

| Deck | Alberta | Carries | Spans (m, along travel) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / posted) |
| --- | --- | --- | --- | --- | --- | --- |
| N1 | 81038-1 | Henday NB and the loop lane, over 100 Avenue | 25.0, 43.0 | 26 deg | -21.5 to 6.1 | 6.2 / 5.4 |
| N2 | 81038-5 | Henday NB over Stony Plain Road | 49.1 | square | -14.3 to 6.4 | 6.2 / 5.4 |
| S1 | 81038-6 | Henday SB and the loop lane, over Stony Plain Road | 51.4 | square | -23.2 to 8.6 | 6.0 / 5.4 |
| S2 | 81038-7 | Henday SB over 100 Avenue | 46.0, 25.0 | 27 deg | -17.6 to 8.4 | 6.5 / 5.4 |
| NW | 81038-8 | North-to-west ramp over 100 Avenue | 34.8 | 9 deg | 5.45 each side | 7.0 / 5.6 |
| SE | 81038-9 | South-to-east ramp over Stony Plain Road | 39.1 | 10 deg | -5.4 to 4.6 | 5.8 / 5.5 |

- Both Henday carriageways run up to 400 m past the outer decks, on 4:1 grass slopes. The NW, SE and loop ramps are drawn over their mapped length.
- The loop ramps start where their lane leaves the wide deck (`APPROACH_HOLD` keeps the approach at full deck width to there).
- Not modelled: Stony Plain Road and 100 Avenue (the sim draws them), the other ramps, guardrail, signs.

## Sourced

- **Plan:** OSM. **Heights:** 2018 LiDAR; the median deck top is within 0.15 m of the DSM on every deck, and every road meets its deck.
- **Spans, girder type and clear roadway:** Alberta export. **Girder counts, S2's three columns, posted clearance:** the 2013 inspections.
- **2019 aerial:** deck edges (within 0.7 m of the edges measured on the LiDAR), expansion joints (abutment stations and skews), the pier between the 100 Avenue carriageways, lane lines, the west barriers.
- Skew: Alberta gives 30 degrees for N1 and S2, 8 for NW and -13 for SE. The joints on the aerial read 26, 27, 9 and 10; the model follows the joints.

## Assumed (flagged)

- Girder depth (span / 20, at most 2.5 m, less where the clearance needs it). N1's girder count (11) and columns (three, as S2). Column size.
- The strip about 3.5 m wide outside the west barrier on S1 and S2 is drawn as concrete. The inspections list no sidewalk, and no street frame shows it.
- Ramp roadway 8.6 m, 4:1 slopes, lamps every 60 m (two are visible on the aerial at that spacing).

## Sim checks for William

- Whether the sim draws its own Henday decks here and doubles up.
- The loop lanes where they leave N1 and S1: road edge lines cross there, and two road surfaces overlap at nearly the same level.
- The Henday approaches where they join the sim's road.

## Rebuilding

`python -I -c "import sys; sys.path.insert(0, 'scenery-edmonton-bridges/tools'); import site_h38; site_h38.sample()"` (needs the gitignored LiDAR clips, `fetch-site-data.py H38`), then `python -I scenery-edmonton-bridges/tools/gen_bridges.py h38`.
