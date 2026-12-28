# Z460 CN over Mink Creek: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z460.py`. Model `br_z460_cn_mink_creek` (LOD vertices 1992 / 948), placed at 53.526456, -114.362604, on the sim's own ground (no LiDAR here). **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The model stands on the sim ground at one end: look for a floating or sunk far end.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z460` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z460-cn-mink-creek` and then `python scenery-edmonton-bridges/tools/site_z460.py --sample`.
