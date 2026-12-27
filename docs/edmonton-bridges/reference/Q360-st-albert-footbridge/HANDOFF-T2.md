# Q360 Footbridge over St. Albert Trail: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q360.py`, . Model `br_q360_st_albert_footbridge` (LOD vertices 13608 / 2500 / 948), placed at 53.6425, -113.6256, datum 656.00 m. **Not compiled into the package and not seen in the sim.**

Footbridge over St. Albert Trail (1971): a 38.8 m concrete girder span with hoop screens, and long ramps that turn back on themselves.

- The City aerial does not reach this site.
- A tree hides the ramp about 35 to 55 m from the north-east end in the LiDAR; its level there is a straight line between the two sides.

**Sourced:** plan: OSM, moved 1.6 m onto the deck in the LiDAR; levels: 2018 LiDAR, less the railings and hoops.

**Assumed:** pier stations on the ramps (the record gives 12 spans, most of 11 m), girder depths, deck height below the LiDAR tops.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q360` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q360-st-albert-footbridge` and then `python scenery-edmonton-bridges/tools/site_q360.py --sample`.
