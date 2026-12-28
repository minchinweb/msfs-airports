# Z440 CPKC bridge at Gwynne, west: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z440.py`. Model `br_z440_cpkc_gwynne_west` (LOD vertices 1180), placed at 52.986573, -113.218607, on the sim's own ground (no LiDAR here). **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The model stands on the sim ground at its west end: look for a floating or sunk far end.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z440` (needs shapely).
