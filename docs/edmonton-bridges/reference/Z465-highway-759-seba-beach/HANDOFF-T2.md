# Z465 Highway 759 over CN, Seba Beach: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z465.py`. Model `br_z465_highway_759_seba_beach` (LOD vertices 4808 / 2500 / 948), placed at 53.577700, -114.738600, datum 750.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z465` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z465-highway-759-seba-beach` and then `python scenery-edmonton-bridges/tools/site_z465.py --sample`.
