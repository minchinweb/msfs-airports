# Z442 Highway 13 over CPKC, Bittern Lake: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z442.py`. Model `br_z442_highway_13_bittern_lake` (LOD vertices 4584 / 2500 / 948), placed at 53.005832, -113.067858, on the sim's own ground (no LiDAR here). **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The model stands on the sim ground at its west end, and the deck is level: look for a step or gap at either end.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z442` (needs shapely).
