# Z448 Highway 13 over CPKC, Wetaskiwin: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z448.py`. Model `br_z448_highway_13_wetaskiwin` (LOD vertices 4768 / 2500 / 948), placed at 52.988908, -113.381490, on the sim's own ground (no LiDAR here). **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The model stands on the sim ground at one end: look for a floating or sunk far end. The deck is level.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z448` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z448-highway-13-wetaskiwin` and then `python scenery-edmonton-bridges/tools/site_z448.py --sample`.
