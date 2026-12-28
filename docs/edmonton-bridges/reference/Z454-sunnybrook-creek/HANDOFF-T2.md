# Z454 Former railway bridge at Sunnybrook Creek: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z454.py`. Model `br_z454_sunnybrook_creek` (LOD vertices 4408 / 2500 / 948), placed at 53.182766, -114.239635, on the sim's own ground (no LiDAR here). **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The model stands on the sim ground at one end: look for a floating or sunk far end.
- The real east end is ragged or hidden by trees.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z454` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z454-sunnybrook-creek` and then `python scenery-edmonton-bridges/tools/site_z454.py --sample`.
