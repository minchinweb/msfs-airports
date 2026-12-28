# Z419 Main Street, Ardrossan: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z419.py`, a configuration for `tools/interchange.py`. Model `br_z419_ardrossan_main_street` (LOD vertices 2196 / 948), placed at 53.5528, -113.1407, datum 703.00 m. **Compiled 2026-12-27; not seen in the sim.**

Main Street over the creek in Ardrossan: a 12 m slab bridge of 2025 that replaced a 6 m bridge of 1960.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| R | 07859-2 | 12.0 | -4.9 to 7.5 | 0.0 |

- The LiDAR is older than the bridge. The road is taken to be at the level it had in 2018.

**Sourced:** plan from OSM; span and clear roadway (Alberta); road level (2018 LiDAR); walk, guardrail and fence (Street View, May 2026).

**Assumed:** slab depth, walk width, square ends. The black fence is drawn as a grey railing.

## Sim checks for William

- The road has no step at either end of the bridge.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z419` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z419-ardrossan-main-street` and then `python scenery-edmonton-bridges/tools/site_z419.py --sample`.
