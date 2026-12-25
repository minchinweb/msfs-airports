# H41 Henday / 137 Avenue: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_h41.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h41_henday_137_avenue` (3,664 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6006, -113.6300, datum 678.00 m. The package builds (exit 0). **Not seen in the sim.**

The Henday over the CN line (two decks) and over 137 Avenue (two decks). Four structures (2011), one span each, in one model.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| E1 | 85085-1 | Eastbound, over CN | 21 | -12.2 to 5.3 | 8.5 / none |
| E2 | 85086-2 | Eastbound, over 137 Avenue | 44.3 | -15.3 to 6.8 | see note / none |
| W2 | 85086-1 | Westbound, over 137 Avenue | 44 | -14.9 to 11.1 | see note / none |
| W1 | 85085-2 | Westbound, over CN | 21 | -6.3 to 11.2 | 7.1 / none |

- The outer lane of each 137 Avenue deck is hatched off in the aerial and is drawn that way.
- The CN decks are skewed about 35 degrees in the aerial; Alberta publishes 30. The measured skew is used.
- Their edges are pinned to the 17.55 m Alberta width, because the LiDAR edges run onto the fill.
- "See note": the survey's bare ground under this deck is filled in from the slopes beside it, so the model's figure is not a real clearance.

**Sourced:** plan from OSM; levels and deck edges from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** The start and spacing of the hatching bars. Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The CN track under the southwest pair, and the white hatching on the 137 Avenue decks.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h41`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H41-henday-137-avenue` and then `python scenery-edmonton-bridges/tools/site_h41.py --sample`.
