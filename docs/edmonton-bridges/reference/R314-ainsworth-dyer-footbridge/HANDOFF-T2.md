# R314 Ainsworth Dyer Footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r314.py`, on the shared `tools/riverfoot.py`. Model `br_r314_ainsworth_dyer_footbridge` (LOD vertices 21480 / 10000 / 2500 / 948), placed at 53.5550, -113.3983, datum 611.10 m. **Not compiled into the package and not seen in the sim.**

R314 Ainsworth Dyer Footbridge is a five-span box-truss footbridge with a plank deck and two lookouts.

- The river under it is flattened to the datum by `terrain.py`, as for the other river bridges.

**Sourced:** plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it; levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it; Alberta Structure-Export.csv (82190-1): spans, type, year; trusses, lookouts, piers: 2019 aerial, 2018 LiDAR, panorama on Commons; the Alberta record lists four of the five spans.

**Assumed:** deck level: the roof bracing hides the deck in the LiDAR, so it is the lowest returns (0.3 m or so); the half-round notch in each pier top is left out.

## Sim checks for William

- Both ends meet their paths without a step.
- The piers stand in the water and the river is flat around them.
- The colours suit the real bridge.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r314` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R314-ainsworth-dyer-footbridge` and then read the levels again and type them into `LEVELS` (riverfoot.py takes them by hand).
