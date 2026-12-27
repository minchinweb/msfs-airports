# R313 Capilano Footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r313.py`, on the shared `tools/riverfoot.py`. Model `br_r313_capilano_footbridge` (LOD vertices 25976 / 10000 / 2500 / 948), placed at 53.5633, -113.4193, datum 611.50 m. **Not compiled into the package and not seen in the sim.**

R313 Capilano Footbridge is a five-span deck-truss footbridge with a plank deck and two lookouts.

- The river under it is flattened to the datum by `terrain.py`, as for the other river bridges.

**Sourced:** plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it; levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it; Alberta Structure-Export.csv (82186-1): spans, type, year; truss depth (2.0 m) and lamp posts: their shadows on the river in the 2019 aerial, scaled by the deck width.

**Assumed:** panel length, pier size, sides the lamps stand on.

## Sim checks for William

- Both ends meet their paths without a step.
- The piers stand in the water and the river is flat around them.
- The colours suit the real bridge.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r313` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R313-capilano-footbridge` and then read the levels again and type them into `LEVELS` (riverfoot.py takes them by hand).
