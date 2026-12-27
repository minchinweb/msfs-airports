# Z363 Children's Bridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z363.py`, . Model `br_z363_childrens_bridge` (LOD vertices 4056 / 948), placed at 53.6322, -113.6317, datum 651.00 m. **Not compiled into the package and not seen in the sim.**

Children's Bridge over the Sturgeon River, St. Albert (1980): a cable-stayed steel footbridge of 13.3 and 40.3 m with one mast.

- The City aerial does not reach this site.
- The LiDAR shows a mast 14 m above the river 44 m from the north end, with stays falling to both sides. Alberta's spans (13.3 and 40.3 m) put the pier at the same place.

**Sourced:** plan: OSM; deck level, mast height and stay slope: 2018 LiDAR.

**Assumed:** mast shape (two legs with a crossbeam), one stay each way on each side, white steel, deck depth: no photo was found.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z363` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z363-childrens-bridge` and then `python scenery-edmonton-bridges/tools/site_z363.py --sample`.
