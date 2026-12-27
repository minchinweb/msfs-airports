# W382 Whitemud / 163 Street footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w382.py`, built on the shared footbridge builder `tools/footbridge.py`. Model `br_w382_whitemud_163_street_footbridge` (LOD vertices 6712 / 2500 / 948), placed at 53.5120, -113.6036, datum 668.00 m. **Not compiled into the package and not seen in the sim.**

163 Street footbridge over Whitemud Drive (1978): two arched concrete girder spans with hoop screens.

- The deck line is 1.0 m left of the OSM line, where the LiDAR and the aerial put it.
- Deck level is the LiDAR top less 2.4 m for the screens or top chords.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder depth and pier size, read by eye from a street photo.

## Sim checks for William

- The path ramps where they meet the sim terrain.
- The mesh of the screens is left out; only posts and rails are drawn.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w382` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W382-whitemud-163-street-footbridge` and then `python scenery-edmonton-bridges/tools/site_w382.py --sample`.
