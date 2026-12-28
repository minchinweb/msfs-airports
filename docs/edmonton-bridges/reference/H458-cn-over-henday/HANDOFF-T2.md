# H458 CN over Anthony Henday Drive: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_h458.py`. Model `br_h458_cn_anthony_henday` (LOD vertices 9280 / 2500 / 948), placed at 53.565200, -113.660600, datum 677.00 m. **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The piers stand clear of both carriageways and the ramp.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py h458` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H458-cn-over-henday` and then `python scenery-edmonton-bridges/tools/site_h458.py --sample`.
