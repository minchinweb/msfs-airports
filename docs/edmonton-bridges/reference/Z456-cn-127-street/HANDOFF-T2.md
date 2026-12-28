# Z456 CN over 127 Street: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z456.py`. Model `br_z456_cn_127_street` (LOD vertices 4336 / 2500 / 948), placed at 53.583600, -113.541200, datum 666.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Four parallel tracks: the sim may show switches here.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z456` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z456-cn-127-street` and then `python scenery-edmonton-bridges/tools/site_z456.py --sample`.
