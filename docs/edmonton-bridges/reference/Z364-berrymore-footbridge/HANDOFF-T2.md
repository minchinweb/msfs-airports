# Z364 Berrymore footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_z364.py`, . Model `br_z364_berrymore_footbridge` (LOD vertices 4424 / 2500 / 948), placed at 53.6416, -113.6199, datum 651.00 m. **Not compiled into the package and not seen in the sim.**

Berrymore footbridge over the Sturgeon River, St. Albert (1982): three concrete girder spans of 22, 20 and 22 m.

- The City aerial does not reach this site.

**Sourced:** plan: OSM, moved 0.5 m onto the deck in the LiDAR; levels: 2018 LiDAR.

**Assumed:** railing height (1.25 m), girder depth, pier size: no photo was found.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z364` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z364-berrymore-footbridge` and then `python scenery-edmonton-bridges/tools/site_z364.py --sample`.
