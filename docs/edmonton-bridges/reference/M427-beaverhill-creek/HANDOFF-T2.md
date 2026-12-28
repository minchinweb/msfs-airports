# M427 Highway 15 and CN over Beaverhill Creek: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_m427.py`. Model `br_m427_beaverhill_creek` (LOD vertices 5296 / 2500 / 948), placed at 53.682500, -112.585000, datum 662.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- Both the trestle and the highway bridge cross the creek, not the bank.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py m427` (needs shapely).
