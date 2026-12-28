# Z422 Range Road 231 over CN: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z422.py`. Model `br_z422_range_road_231_cn` (LOD vertices 3924 / 948), placed at 53.574500, -113.268600, datum 670.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The new embankments meet the road at both ends. The service road junction 45 m south is not modelled.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z422` (needs shapely).
