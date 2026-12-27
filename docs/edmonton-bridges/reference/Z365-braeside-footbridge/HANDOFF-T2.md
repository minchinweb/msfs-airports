# Z365 Braeside Ravine footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z365.py`, . Model `br_z365_braeside_footbridge` (LOD vertices 2680 / 948), placed at 53.6420, -113.6092, datum 665.00 m. **Not compiled into the package and not seen in the sim.**

Braeside Ravine footbridge, St. Albert (1974): a low concrete footbridge of four short spans under trees.

- The City aerial does not reach this site.
- Trees cover it from above, so it will hardly show from the air.

**Sourced:** plan: OSM; spans: Alberta; width: OSM.

**Assumed:** deck level (trees hide the deck in the LiDAR, so it runs straight between the banks), span order, railings: no photo was found.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z365` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z365-braeside-footbridge` and then `python scenery-edmonton-bridges/tools/site_z365.py --sample`.
