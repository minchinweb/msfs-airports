# R300 Terwillegar Park Footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_r300.py`, on the shared `tools/riverfoot.py`. Model `br_r300_terwillegar_park_footbridge` (LOD vertices 12824 / 2500 / 948), placed at 53.4812, -113.5982, datum 619.80 m. **Not compiled into the package and not seen in the sim.**

R300 Terwillegar Park Footbridge is a three-span stressed-ribbon footbridge with white folded canopies over its two river piers.

- The river under it is flattened to the datum by `terrain.py`, as for the other river bridges.

**Sourced:** plan: centreline fitted to the deck in the 2018 LiDAR; stations of piers and lookouts read from the 2019 aerial along it; levels: 2018 LiDAR (NRCan, CGVD2013); DATUM is the river level in it; Alberta Structure-Export.csv (85350-1): spans, type, year; deck thickness 0.465 m, 86 precast panels 5.3 m wide: published descriptions (Structurae; construction papers); canopies and plazas: 2018 LiDAR (2 m cuts) and 2019 aerial; photo from downstream on Commons.

**Assumed:** pier size, the masts and struts of the canopies (seen only from far off).

## Sim checks for William

- Both ends meet their paths without a step.
- The piers stand in the water and the river is flat around them.
- The colours suit the real bridge.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py r300` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py R300-terwillegar-park-footbridge` and then read the levels again and type them into `LEVELS` (riverfoot.py takes them by hand).
