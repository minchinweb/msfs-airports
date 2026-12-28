# Z464 CN Sundance Spur bridge: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z464.py`. Model `br_z464_cn_sundance_spur` (LOD vertices 760), placed at 53.494814, -114.532586, on the sim's own ground (no LiDAR here). **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The model stands on the sim ground at one end: look for a floating or sunk far end.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z464` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z464-cn-sundance-spur` and then `python scenery-edmonton-bridges/tools/site_z464.py --sample`.
