# Y81 Yellowhead / Victoria Trail: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y81.py`, a configuration for `tools/interchange.py`. Model `br_y81_yellowhead_victoria_trail`, placed at 53.5748, -113.3836 with datum 648.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 78520-1 (B163, 1978), Victoria Trail / 118 Avenue over Yellowhead Trail, with the path on its east side. Two spans of 43.9 and 37.8 m. The approaches run 100 m each way. Yellowhead Trail and the ramps are left to the sim.

The pedestrian culvert under 118 Avenue just south (B166) is underground and is not modelled.

## Sourced

- **Plan:** OSM. The skewed joints and the deck edges were checked on the City 2019 aerial. Joints and pier run parallel to Yellowhead, 17 degrees off square; Alberta lists no skew.
- **Splay:** the 2018 LiDAR puts the west edge 21 m from the northbound line at the north end and about 29 m at the south end, where a ramp leaves. The southbound deck widens to match (`t1`).
- **Heights and deck edges:** 2018 LiDAR (`elevation/y81-samples.json`). Decks at about 649.4 m, Yellowhead at about 641.6 m.
- **Spans, clearance:** Alberta export. The 33.9 m gross width matches the LiDAR at mid-bridge. The model clears the road by 5.4 m; the published figure is 5.3 m.

## Assumed

- The bridge is one structure. It is drawn as two road decks and a path deck side by side. The west edge is straight; the real one curves slightly.
- Precast girders about 1.7 m deep, six and seven per road deck. Three round columns per road deck and one under the path.
- The ramp that leaves at the south-west corner is not drawn. No lamps or signals.

## To check in the sim

1. The south-west corner, where the sim's ramp leaves the wide end of the deck.
2. The approaches against the sim's intersections at both ends.
