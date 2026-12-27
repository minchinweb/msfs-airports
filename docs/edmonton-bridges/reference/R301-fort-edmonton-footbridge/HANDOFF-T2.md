# R301 Fort Edmonton Footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r301.py`, on the shared `tools/riverfoot.py`. Model `br_r301_fort_edmonton_footbridge` (LOD vertices 24304 / 10000 / 2500 / 948), placed at 53.4953, -113.5904, datum 619.00 m. **Not compiled into the package and not seen in the sim.**

R301 Fort Edmonton Footbridge is a three-span suspension footbridge with concrete-capped steel towers standing on round lookouts.

- The river under it is flattened to the datum by `terrain.py`, as for the other river bridges.

**Sourced:** plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it; levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it; Alberta Structure-Export.csv (85308-1): spans, type, year; towers, caps, shelter plates, round platforms, cable line: photos on Commons, 2018 LiDAR (1.5 m cuts) and 2019 aerial.

**Assumed:** hanger spacing (3.45 m), pier thickness, size of the opening in the pier.

## Sim checks for William

- Both ends meet their paths without a step.
- The piers stand in the water and the river is flat around them.
- The colours suit the real bridge.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r301` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R301-fort-edmonton-footbridge` and then read the levels again and type them into `LEVELS` (riverfoot.py takes them by hand).
