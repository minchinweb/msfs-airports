# Y70 Yellowhead / 156 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y70.py`, a configuration for `tools/interchange.py`. Model `br_y70_yellowhead_156_street`, placed at 53.5798, -113.5910 with datum 674.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

- Alberta 85162-1 (2007): 156 Street over Yellowhead Trail, two spans of 33.5 and 30 m.
- Alberta 85163-1 (2006): 156 Street over the CN tracks, 170 m further north, one span of 39.24 m.
- 156 Street between them and up to 150 m past each end.

Yellowhead Trail, the ramps and the tracks are left to the sim.

## Sourced

- **Plan:** OSM, checked on the City 2019 aerial. The Yellowhead pier falls between the carriageways.
- **Heights and deck edges:** 2018 LiDAR (`elevation/y70-samples.json`). Decks at about 685.8 m over Yellowhead and 689 m over the tracks.
- **Spans, gross widths, steel girders:** Alberta export.

## Assumed

- Each structure is one deck in reality. It is drawn as two road decks and a footway deck side by side. Ends and pier are skewed parallel to Yellowhead (10 degrees) and to the tracks (29 degrees), as the aerial shows; Alberta lists no skew.
- Clearance: Alberta publishes none. The model has about 5.4 m over Yellowhead. The build report's 2.9 and 3.8 m over the tracks come from bare earth interpolated under the deck. Where the track bed shows in the LiDAR (679.6 m), the clearance is about 7.3 m.
- Girders 1.5 m deep over the road and 1.8 m over the tracks, in weathering steel. Three columns per road deck. No lamps, signals or sign gantries.

## To check in the sim

1. The short dips at the abutments: up to 9 % over about 8 m on the southbound side, where the LiDAR ground falls away beside the deck.
2. The approach roads against the sim's ramp intersections.
