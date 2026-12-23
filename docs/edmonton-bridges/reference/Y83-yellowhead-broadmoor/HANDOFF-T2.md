# Y83 Yellowhead at Broadmoor: Tier 2 handoff

Built 2026-12-14: `scenery-edmonton-bridges/tools/site_y83.py`, a configuration for `tools/interchange.py` (the H50 code). Model `br_y83_yellowhead_broadmoor` (about 21,500 polygons, 2 chunks, automatic LODs), placed at 53.570, -113.328 with datum altitude 660.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Seven 2016 Alberta structures, drawn as nine decks. SE and the Broadmoor Boulevard deck each carry two OSM lines.

| Deck | Alberta | OSM way | Spans (m) | Girders | Over |
| --- | --- | --- | --- | --- | --- |
| E | 76339-4 | 61014754 | 32, 53, 39.075 | WG | WS ramp, CPKC tracks |
| W | 76339-5 | 61188097 | 39.85, 53, 32 (export order reversed) | WG | the same |
| SE + SEb | 76339-3 | 445256282, 103485468 | 45, 37, 46, 32 (reversed) | WG | WS ramp, CPKC, Henday NE ramp |
| ER1 | 76649-3 | 377313189 | 57.71, 54.31, 47 | NU | WS ramp, CPKC, Henday NE ramp |
| ER2 | 76649-4 | 377313182 | 51, 51 | NU | the SE ramp |
| WR | 76649-2 | 274080406 | 48.84 | WG | WS ramp |
| BRS + BRN | 76648-7 | 361933512; 1289752013 + 318017032 | 44.85, 37.3, 36.85 | NU | Highway 16 both ways, WS ramp, the westbound off-ramp |

- **Roads:** both Highway 16 carriageways run 400 m past the decks. The ramp chains are SE (Broadmoor lane and Lloydminster lanes), ER, WR, the Henday NB to Broadmoor ramp, the link to the WS ramp, and both Broadmoor carriageways. All sit on 4:1 embankments.
- **Not drawn:** H50's WS ramp, the Henday NE ramp, the westbound off-ramp and the CPKC tracks. The sim draws them, and here they only keep the piers clear.
- **Joins to H50:** the Highway 16 decks and the SE ramps join H50's chains at about lon -113.3365. Ways 444831505 and 32831646 are stored twice in `geometry.json`, with a Y83 part and an H50 part. They are used only as roads under the decks, never as chains.
- **New in `interchange.py`:** a deck may now span consecutive OSM ways (`ways`), as BRN does.

## Sourced

- **Plan:** OSM.
- **Spans, girder type, clear roadway, clearances:** the Alberta Structure-Export.csv (`geometry.json`, `alberta_structures`).
- **Heights:** 2018 LiDAR (`elevation/y83-samples.json`). Deck tops against the DSM footprint median:

  | Deck | Model | DSM median |
  | --- | --- | --- |
  | E | 676.99 | 677.10 |
  | W | 677.28 | 677.38 |
  | SE | 678.27 | 678.42 |
  | SEb | 678.13 | 678.24 |
  | ER1 | 679.24 | 679.35 |
  | ER2 | 682.84 | 682.94 |
  | WR | 670.70 | 670.90 |
  | BRS | 680.11 | 680.27 |
  | BRN | 680.16 | 680.30 |

- **Modelled clearances:** within 0.15 m of the published figures on E, W, ER1 and WR. ER2 and Broadmoor have 0.5 to 1.2 m to spare. SE is 6.5 m against 7.35 m: its LiDAR deck is too low for both the span depth and the published clearance.

## Assumed (flagged)

- **Pier stations:** `interchange._solve`. The least pier clearance is 1.0 m (SE, ER2).
- **Deck ends against the LiDAR:**
  - At the far ends, open deck turns to fill within 6 m of the modelled abutments.
  - At the west end of SE and SEb, the first returns are still 3 to 4 m above bare earth 24 m beyond the abutment. That could be more structure, retained fill or H50's ramps. Check it in the sim.
- **SEb:** placed by projecting SE's stations onto its own line, and its east abutment is clamped to the end of that line.
- **Deck widths:**
  - SE splits 10.8 m (Lloydminster lanes) and 6.5 m (Broadmoor lane) of the 17.3 m clear roadway.
  - Broadmoor splits 10.5 m (southbound) and 13.5 m (northbound plus the shared path) of the 24.2 m.
- **Other assumptions:** girder and column counts, cap sizes, ramp widths (8.6 m; 11 m on the Lloydminster lanes), lamps on Highway 16 and Broadmoor.

## Sim checks for William

- The H50 / Y83 seam at lon -113.3365, on Highway 16 and the SE ramps: look for steps and doubled slopes.
- The west end of SE (see above).
- The CPKC tracks and the WS ramp should pass clear under E, W, SE and ER1.
- The Broadmoor deck and its shared path against the sim's own road.

## Rebuilding

`python -I -c "import sys; sys.path.insert(0, 'scenery-edmonton-bridges/tools'); import site_y83; site_y83.sample()"`, then `python -I scenery-edmonton-bridges/tools/gen_bridges.py y83`. The LiDAR clips are gitignored (`fetch-site-data.py Y83`).
