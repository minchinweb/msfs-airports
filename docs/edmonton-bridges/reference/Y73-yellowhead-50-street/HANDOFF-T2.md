# Y73 Yellowhead / 50 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y73.py`, a configuration for `tools/interchange.py`. Model `br_y73_yellowhead_50_street`, placed at 53.5824, -113.4183 with datum 655.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 82247-1 (B273, 1996), the L. Leclerc Bridge, 50 Street over Yellowhead Trail, with the shared-use path on its east side. Two spans of 32.5 and 29 m. The approaches run 60 m each way. Yellowhead Trail and the ramps are left to the sim.

The CN overpass over 50 Street, 130 m north (B280), is a separate bridge and is not modelled.

## Sourced

- **Plan:** OSM. The joints, both deck edges and the pier line (on Yellowhead's median barrier) were checked on the City 2019 aerial. The ends are square.
- **Heights and deck edges:** 2018 LiDAR (`elevation/y73-samples.json`). Decks at about 656.1 m, Yellowhead at about 648.7 m.
- **Spans, 30.4 m gross width, clearance:** Alberta export. The model clears the road by 5.4 m, the published figure.

## Assumed

- The bridge is one structure. It is drawn as two road decks and a path deck side by side.
- Precast girders 1.6 m deep, six per road deck. Three round columns per road deck and one under the path.
- The median is a barrier with a rail, not the raised median on the aerial. No lamps or signals.

## To check in the sim

1. The approaches against the sim's ramp intersections, which sit right at both ends.
2. The decks meeting along the median and along the path.
