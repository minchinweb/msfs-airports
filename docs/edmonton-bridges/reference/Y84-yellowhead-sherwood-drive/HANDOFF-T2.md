# Y84 Highway 16 / Sherwood Drive: Tier 2 handoff

Built 2026-12-14: `scenery-edmonton-bridges/tools/site_y84.py`, a configuration for `tools/interchange.py`. Model `br_y84_yellowhead_sherwood_drive` (about 5,300 polygons, 1 chunk, automatic LODs), placed at 53.5703, -113.2954 with datum altitude 660.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 76647-1 (2016) carries Sherwood Drive and the Trans Canada Trail over Highway 16. It has two NU spans of 40.85 m on one pier in the Highway 16 median. It is drawn as three decks sharing that pier:

| Deck | Carries | Width |
| --- | --- | --- |
| SB | southbound, OSM 103574817 + 1279517118 | 12.0 m |
| NB | northbound, 1279517115 + 237531994 | 13.0 m |
| PATH | the trail, 617217494 | 4.0 m |

Both Sherwood Drive carriageways (Sherwood Drive and 33 Street NE) and the path run on 4:1 embankments to where they meet grade. Highway 16 and the diamond ramps are left to the sim.

## Sourced

- **Plan:** OSM.
- **Structure:** spans, 27.9 m clear roadway and 5.9 m clearance from the Alberta export (`geometry.json`, `alberta_structures`).
- **Heights:** 2018 LiDAR (`elevation/y84-samples.json`).
  - Deck tops (model / DSM median): SB 686.91 / 687.00, NB 686.88 / 687.04, path 686.89 / 687.11.
  - Modelled clearance over Highway 16: 6.2 to 6.3 m, against the published 5.9 m.

## Assumed (flagged)

- **Pier station.** `interchange._solve`, shifted 3.5 m south of the crossings' midpoint (`shift`). The 2018 first returns show open deck that far past the unshifted abutments at the south end, and not yet at the north end. After the shift the ends agree with the LiDAR to within about 3 to 6 m. The pier clears both carriageways by 7 m.
- **The northbound deck fit.** The 2018 LiDAR caught a vehicle 3 m tall over 24 m of the northbound deck.
  - The site sets `DECK_REF_PCT = 30`, so first returns are kept around the 30th percentile instead of the median.
  - The deck is fitted with a straight line, because the kept returns cover only part of it.
  - Both rules are in `interchange.py` and leave the other sites unchanged; their regenerated output is byte-identical.
- **The three-way split.** 12.0 + 13.0 + 4.0 m, against the export's 27.9 m clear roadway (gross width blank).
- **Columns.** Two per deck. The 2023 Mapillary frame shows a cap on four round columns at the median.
- **Other assumptions:** girder count, lamps.

## Sim checks for William

- The deck against the sim's own Sherwood Drive road.
- Highway 16 clear underneath, with the pier in the median.
- The trail deck beside the northbound deck.

## Rebuilding

`python -I -c "import sys; sys.path.insert(0, 'scenery-edmonton-bridges/tools'); import site_y84; site_y84.sample()"`, then `python -I scenery-edmonton-bridges/tools/gen_bridges.py y84`. The LiDAR clips are gitignored (`fetch-site-data.py Y84`).
