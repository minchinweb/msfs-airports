# Y65 Yellowhead / 184 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y65.py`, a configuration for `tools/interchange.py`. Model `br_y65_yellowhead_184_street`, placed at 53.5727, -113.6393 with datum 679.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 85130-1 (2004): 184 Street over Yellowhead Trail, two steel spans of 45 and 42 m, with the path on its west side. 184 Street runs 150 m past each end. Yellowhead Trail and the ramps are left to the sim. The overpass over the CN tracks at 118 Avenue (Alberta 85131-1), about 230 m south, is not modelled.

## Sourced

- **Plan:** OSM, checked on the City 2019 aerial. The pier falls in Yellowhead's median and the abutments match the deck joints.
- **Heights and deck edges:** 2018 LiDAR (`elevation/y65-samples.json`). Deck at about 692.2 m, Yellowhead at about 683.9 m.
- **Spans, gross width (27.2 m), steel girders:** Alberta export.

## Assumed

- The deck is one structure in reality. It is drawn as two road decks and a path deck side by side. The ends are square, as the joints on the aerial are.
- Girders 1.8 m deep in weathering steel. That leaves 6.1 m over Yellowhead; Alberta publishes no clearance.
- Round columns. Alberta lists rectangular pier shafts, with no count.
- The path deck's joints are set about 1 m from the road deck's. No lamps or sign gantries.

## To check in the sim

1. The approach roads against the sim's ramp intersections, north and south.
2. The south end of the model, which stops short of the 118 Avenue overpass.
