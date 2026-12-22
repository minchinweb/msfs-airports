# Y66 Yellowhead / 178 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y66.py`, a configuration for `tools/interchange.py`. Model `br_y66_yellowhead_178_street`, placed at 53.5719, -113.6312 with datum 678.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 78728-1 (eastbound) and 78728-2 (westbound), both 1981: Yellowhead Trail over the CN tracks. Each has three steel spans of 41.5, 52 and 41.5 m. Each carriageway runs 150 m before its deck. After it, the eastbound road stops at 38 m and the westbound at 55 m, where the mapped ways end. No street passes under these bridges.

## Sourced

- **Plan:** OSM, checked on the City 2019 aerial. The piers stand clear of the mapped tracks by 2.6 m or more.
- **Heights and deck edges:** 2018 LiDAR (`elevation/y66-samples.json`). Decks at about 691.2 m, tracks at about 681.5 m.
- **Widths:** the LiDAR shows about 24 m eastbound and 21 m westbound. Alberta's 14.5 m gross width is older than the widening, so it was not used.
- **Clearance:** 7.3 m in the model, 7.2 m published.

## Assumed

- Square ends and piers. The real ones are skewed 60 degrees, so the real deck corners reach much further along the road on one side than the other. The aerial shows the joints.
- Girders about 2.1 m deep in weathering steel, four and three columns per pier, no lamps or sign gantries.
- The eastbound ramp lane (OSM 273839599) is part of the eastbound deck. Its separate approach west of the bridge is left to the sim.

## To check in the sim

1. The square ends against the tracks and side slopes.
2. The eastbound ramp where it joins the deck at the west end.
3. The short road ends just past each deck, where the model hands over to the sim road on the embankment.
