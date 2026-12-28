# Z466 CN over the Sturgeon River, Villeneuve: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z466.py`. Model `br_z466_cn_sturgeon_river` (LOD vertices 14956 / 2500 / 948), placed at 53.657600, -113.761800, datum 656.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The two concrete piers stand clear of Highway 633 and Range Road 263.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z466` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z466-cn-sturgeon-river-villeneuve` and then `python scenery-edmonton-bridges/tools/site_z466.py --sample`.
