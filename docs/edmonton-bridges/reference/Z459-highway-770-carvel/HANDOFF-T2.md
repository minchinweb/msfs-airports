# Z459 Highway 770 over CN, Carvel: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z459.py`. Model `br_z459_highway_770_carvel` (LOD vertices 5356 / 2500 / 948), placed at 53.529800, -114.219300, datum 747.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z459` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z459-highway-770-carvel` and then `python scenery-edmonton-bridges/tools/site_z459.py --sample`.
