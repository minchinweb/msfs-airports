# R303 Hawrelak / Buena Vista Footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r303.py`, on the shared `tools/riverfoot.py`. Model `br_r303_hawrelak_footbridge` (LOD vertices 26744 / 10000 / 2500 / 948), placed at 53.5227, -113.5469, datum 617.30 m. **Not compiled into the package and not seen in the sim.**

R303 Hawrelak / Buena Vista Footbridge is a five-span box-truss footbridge whose trusses rise to a peak over the middle span.

- The river under it is flattened to the datum by `terrain.py`, as for the other river bridges.

**Sourced:** plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it; levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it; Alberta Structure-Export.csv (82235-1): spans, type, year; trusses, lookout, pier ends beside the chords: 2019 aerial, 2018 LiDAR, photos on Commons.

**Assumed:** panel length (about 5 m), how far the tall trusses lean in, the depth of the piers' foot.

## Sim checks for William

- Both ends meet their paths without a step.
- The piers stand in the water and the river is flat around them.
- The colours suit the real bridge.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r303` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R303-hawrelak-footbridge` and then read the levels again and type them into `LEVELS` (riverfoot.py takes them by hand).
