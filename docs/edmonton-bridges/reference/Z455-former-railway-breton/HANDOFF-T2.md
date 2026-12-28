# Z455 Former railway bridge near Breton: Tier 2 handoff

Built 2026-12-27: `scenery-edmonton-bridges/tools/site_z455.py`. Model `br_z455_former_railway_breton` (LOD vertices 5336 / 2500 / 948), placed at 53.155450, -114.410327, on the sim's own ground (no LiDAR here). **Compiled 2026-12-27; not seen in the sim.**

What is sourced and what is assumed: `NOTES.md`.

## Sim checks for William

- The model stands on the sim ground at one end: look for a floating or sunk far end.
- Moved 36 m west of the OSM line to match the satellite view: check it against the sim imagery.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py z455` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Z455-former-railway-breton` and then `python scenery-edmonton-bridges/tools/site_z455.py --sample`.
