# W381 Whitemud / 167 Street footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w381.py`, built on the shared footbridge builder `tools/footbridge.py`. Model `br_w381_whitemud_167_street_footbridge` (LOD vertices 23704 / 10000 / 2500 / 948), placed at 53.5121, -113.6104, datum 670.00 m. **Not compiled into the package and not seen in the sim.**

167 Street footbridge over Whitemud Drive (1985): two half-through steel truss spans with hoop screens.

- The deck line is 1.0 m left of the OSM line, where the LiDAR and the aerial put it.
- Deck level is the LiDAR top less 2.3 m for the screens or top chords.
- The ramps at both ends stay above the ground for about 50 m, as the LiDAR shows.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** how far the deck lies below the top chord, the ramps (from OSM and the bare earth).

## Sim checks for William

- The path ramps where they meet the sim terrain.
- The mesh of the screens is left out; only posts and rails are drawn.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w381` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W381-whitemud-167-street-footbridge` and then `python scenery-edmonton-bridges/tools/site_w381.py --sample`.
