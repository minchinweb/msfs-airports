# Z366 Otter Crescent footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z366.py`, . Model `br_z366_otter_crescent_footbridge` (LOD vertices 2744 / 948), placed at 53.6518, -113.6043, datum 651.00 m. **Not compiled into the package and not seen in the sim.**

Otter Crescent footbridge over the Sturgeon River, St. Albert (1998): one 39.7 m concrete girder span.

- The City aerial does not reach this site.

**Sourced:** plan: OSM, moved 0.6 m onto the deck in the LiDAR; levels: 2018 LiDAR.

**Assumed:** railing height (1.25 m) and girder depth: no photo was found.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z366` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z366-otter-crescent-footbridge` and then `python scenery-edmonton-bridges/tools/site_z366.py --sample`.
