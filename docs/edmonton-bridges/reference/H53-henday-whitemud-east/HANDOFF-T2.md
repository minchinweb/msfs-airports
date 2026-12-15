# H53 Henday / Whitemud Drive east: Tier 2 handoff

Built 2026-12-15: `scenery-edmonton-bridges/tools/site_h53.py`, a configuration for `tools/interchange.py`. Model `br_h53_henday_whitemud_east` (5,621 polygons, 1 chunk, 3 LODs, the last 948 vertices), placed at 53.4829, -113.3428 with datum altitude 720.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

| Deck | Alberta | Carries | OSM way | Spans (order as solved) | Abutments along the way | Deck top (ends) | Soffit clearance (model / published) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W | 81157-2 | Whitemud westbound | 62049763 | 29, 37, 37, 29 m | -2.7 to 129.3 m | 731.05 to 729.79 m | 5.5 / 5.4 m |
| E | 81157-1 | Whitemud eastbound | 62049895 | 29, 37, 37, 29 m | 1.3 to 133.3 m | 729.78 to 731.05 m | 5.6 / 5.5 m |

- Piers stand between the C-D road and the Henday on each side and in the Henday median. The solver keeps them at least 1.1 m clear of the assumed road edges.
- Deck tops are within 0.03 m of the 2018 DSM along each deck.
- The Whitemud approaches are drawn up to 400 m beyond each abutment (`MAXAPP`). The Henday and the C-D roads are left to the sim.

## Assumed (flagged)

- Girder form, count and depth: eight concrete girders, depth span / 20 (as solved, 1.68 m on W and 1.61 m on E). The export's span type CBC is not expanded.
- Three round columns per pier (radius 0.6 m, 6 m apart) under a cap.
- No lamps on the decks.

## To check in the sim or against photos

1. No photos were read. Check the girders, pier form and column count against street views.
2. Whether the sim's own Henday cutting and the Whitemud fills meet the abutments without a gap or a ground curtain.
3. The east approaches: the City aerial is blank east of the city limit, so they were checked on LiDAR only.
