# Z502 CN bridge east of Entwistle: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z502.py`. Model `br_z502_cn_east_of_entwistle` (LOD vertices 16640 / 2500 / 948), placed at 53.599600, -114.956100, datum 761.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The two middle towers stand beside the creek, not in it.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z502` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z502.py --sample`.
