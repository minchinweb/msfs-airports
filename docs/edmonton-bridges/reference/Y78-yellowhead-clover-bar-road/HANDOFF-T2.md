# Y78 Yellowhead / Clover Bar Road: Tier 2 handoff

Built 2026-12-14: `scenery-edmonton-bridges/tools/site_y78.py`, a configuration for `tools/interchange.py`. Model `br_y78_yellowhead_clover_bar_road` (about 5,300 polygons, 1 chunk, automatic LODs), placed at 53.570, -113.271 with datum altitude 660.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 76646-1 (eastbound) and 76646-2 (westbound), both 1968. Highway 16 crosses Clover Bar Road and a path on three prestressed box-girder spans of 10.7, 16.8 and 10.7 m. Each structure carries the through lanes and an off-ramp lane, so it is drawn as two decks with the same piers:

| Deck | OSM line | Width |
| --- | --- | --- |
| E | 61014992, eastbound through lanes | 11.0 m |
| Er | 32835450, eastbound off-ramp lane | 6.5 m |
| W | 32831333, westbound through lanes | 11.0 m |
| Wr | 32835663, westbound off-ramp lane | 6.5 m |

Both Highway 16 carriageways run 400 m past the decks, and the two ramps run to where they leave the highway, all on 4:1 embankments. Clover Bar Road and the path are left to the sim.

## Sourced

- **Plan:** OSM. The City 2019 orthophoto is blank here (county land), so the plan was not checked on an aerial.
- **Structure:** spans, 18 m gross deck, 17.1 m clear roadway, 5.3 m clearance (5.31 m measured) and concrete column piers, from the Alberta export and the 2012 inspection forms (`geometry.json`, `alberta_structures`).
- **Heights:** 2018 LiDAR (`elevation/y78-samples.json`). Deck tops against the DSM footprint median:

  | Deck | Model | DSM median |
  | --- | --- | --- |
  | E | 679.70 | 679.83 |
  | Er | 679.57 | 679.69 |
  | W | 679.72 | 679.81 |
  | Wr | 679.55 | 679.68 |

- **Clearance:** bare earth under the middle span is about 673.4 m. With a 0.3 m slab and 0.9 m girders, that gives about 5.2 m clearance, against the published 5.3 m.
- **Why the build report differs:** the report's 3.7 m clearance is sampled at the roads' OSM crossings. Those sit on the toes of the abutment slopes.

## Assumed (flagged)

- **Abutment stations.** They are measured on the 2018 LiDAR (`a0`, a new site option in `interchange.py`), not found by the pier search. Open deck over bare earth runs about 1 to 39 m along the eastbound OSM line and 0 to 37 m along the westbound. The search had pushed the decks 7 m along their lines to clear the roads. The ramp-lane decks are projected from the through decks.
- **Piers.** With the abutments fixed, the piers fall 0.5 to 2.7 m inside the assumed widths of the one-lane roads and the path under them (0.5 m shoulders). The path is the closest, near the east pier of E and Er. That is within OSM's positional error. The inspection forms do not say which span each road uses.
- **Other assumptions:**
  - Girder depth 0.9 m (box girders).
  - Five columns per pier under the through lanes; the forms show at least five on the west pier.
  - Two columns per pier under the ramp lanes.
  - The width split (11.0 + 6.5 m against 18 m gross).
  - No lamps.
- **"Bridge widens to East."** The eastbound form says this; it is not modelled.
- **Known artefact:** where the ramp embankments meet the deck ends, the slope clipping leaves a few sharp grass spikes in plan. This is the same `road_fill` behaviour as at H39.

## Condition

Alberta rates the decks 33.3 and estimates replacement for 2031. The 2025 tender for 76646W is for a deck overlay and pier repairs; no replacement project was found. Recheck before relying on the model past 2030.

## Sim checks for William

- Clover Bar Road and the path should pass clear under the middle and side spans, with no pier on the road or path.
- The decks against the sim's own Highway 16.
- The grass spikes at the ramp ends.

## Rebuilding

`python -I -c "import sys; sys.path.insert(0, 'scenery-edmonton-bridges/tools'); import site_y78; site_y78.sample()"`, then `python -I scenery-edmonton-bridges/tools/gen_bridges.py y78`. The LiDAR clips are gitignored (`fetch-site-data.py Y78`).
