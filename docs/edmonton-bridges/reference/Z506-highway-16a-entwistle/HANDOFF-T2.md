# Z506 Highway 16A over CN, Entwistle: Tier 2 handoff

Built 2026-12-28: `scenery-edmonton-bridges/tools/site_z506.py`. Model `br_z506_highway_16a_entwistle` (LOD vertices 2160 / 948), placed at 53.591300, -114.990100, datum 780.00 m. **Not compiled into the package and not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- South of the bridge the road splits in two. The model draws one road along the northbound line: does it match the sim?

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z506` (needs shapely). To resample the LiDAR, put the two mosaic clips in `elevation/` and run `python scenery-edmonton-bridges/tools/site_z506.py --sample`.
