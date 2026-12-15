# M112 Highway 15 / 99 Avenue: Tier 2 handoff

Built 2026-12-15: `scenery-edmonton-bridges/tools/site_m112.py`, a configuration for `tools/interchange.py` plus a trail bridge of its own. Model `br_m112_hwy15_99_avenue` (2,334 polygons, 1 chunk, 3 LODs, the last 948 vertices), placed at 53.7022, -113.2270 with datum altitude 618.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

| Deck | Alberta | Carries | OSM way | Span | Deck top (model) | Road under |
| --- | --- | --- | --- | --- | --- | --- |
| NEB | 77530-1 (1974) | 99 Avenue north-eastbound | 31881864 | one 32 m FC span | 627.48 m | 620.64 m |
| SWB | 77530-2 (1997) | 99 Avenue south-westbound | 31882207 | one 34 m CBT span | 627.80 m | 620.47 m |
| Trail | 74540-1 (1957) | cycleway | 27239917 | 18.3, 24.4, 18.3 m | 626.42 m | — |

- The 99 Avenue approaches are modelled for up to 150 m beyond each abutment (`MAXAPP`). Highway 15 is left to the sim.
- Each 99 Avenue deck is placed between its 2018 first-return edges (NEB 12.5 m wide, SWB 13.0 m), with a 2.0 m sidewalk on its outer side.
- Modelled soffit clearance over Highway 15: 5.3 m under both decks, against the published 5.3 m (77530-1) and 5.2 m (77530-2).
- The trail deck is flat at the median of its 2018 first returns, less 0.1 m. Its middle span is centred on the two Highway 15 lines; the far abutment sits 1.5 m past the mapped end of the way. Piers stand at s 22.2 and 46.6 m on ground at 618.93 and 618.31 m.

## Assumed (flagged)

- Girder counts and depths: 7 FC girders capped at 1.27 m (Alberta Bridge Load Evaluation Manual) under NEB, 6 CBT girders (1.7 m as solved, cap 1.9 m) under SWB.
- Spill-through abutments under 99 Avenue.
- The 2.0 m sidewalk widths, read from the mapped path offsets.
- The trail bridge's three 1.0 m concrete girders, its piers (two round columns under a cap) and its railings.
- No lamps on any deck.

## To check in the sim or against photos

1. No photos were read. Check the trail bridge's piers and girders and the 99 Avenue railings against street views.
2. Whether the sim's own Highway 15 cutting meets the abutments without a gap or a ground curtain under the decks.
3. The offline preview shows the 99 Avenue spans see-through from above. L113, built by the same `interchange.py`, renders the same way, so this is probably the preview renderer. Confirm in the sim that the deck surface is there.
