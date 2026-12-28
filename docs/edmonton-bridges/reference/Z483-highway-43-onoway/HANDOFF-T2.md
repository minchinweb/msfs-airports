# Z483 Highway 43 over CN, Onoway: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z483.py`. Model `br_z483_highway_43_onoway` (LOD vertices 11420 / 2500 / 948), placed at 53.702700, -114.222200, datum 716.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Range Road 22B and the track pass between the piers of both bridges.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z483` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z483.py --sample`.
