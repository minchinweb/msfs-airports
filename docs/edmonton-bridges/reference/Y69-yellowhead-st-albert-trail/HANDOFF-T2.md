# Y69 Yellowhead / St. Albert Trail: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y69.py`, a configuration for `tools/interchange.py`. Model `br_y69_yellowhead_st_albert_trail`, placed at 53.5811, -113.5570 with datum 666.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 79068-1 (1982), St. Albert Trail over Yellowhead Trail, and 79068-2 (2010), the path bridge on its west side. Both have two 23 m spans. The approaches run up to 150 m each way. Yellowhead Trail and the ramps are left to the sim.

## Sourced

- **Plan:** OSM, checked on the City 2019 aerial. The pier lines fall in Yellowhead's median and the deck edges match.
- **Heights and deck edges:** 2018 LiDAR (`elevation/y69-samples.json`). Decks at about 676.0 m, Yellowhead at about 669.3 m.
- **Spans, clearance, skew:** Alberta export. The model clears the road by about 5.3 m; the published figure is 5.4 m.

The build report's 4.4 m for the southbound half is not real. It samples bare earth at the road's crossing, which the LiDAR interpolates under the deck.

## Assumed

- The road deck is one structure. It is drawn as two halves that meet at the median. Both have the 24 degree skew, at the ends and at the pier, as on the aerial.
- Girders 0.8 m deep, three columns per half, no lamps or signals.
- The median is a barrier with a rail, not the low raised median on the aerial.

The City's Yellowhead work may replace this bridge. The model shows it as mapped in 2026.

## To check in the sim

1. The approach roads against the sim's ramp intersections at both ends. They sit right beside the bridge.
2. The two halves meeting at the median.
