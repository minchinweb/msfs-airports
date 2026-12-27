# W387 Whitemud / 45 Avenue footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w387.py`, built on the shared footbridge builder `tools/footbridge.py`. Model `br_w387_whitemud_45_avenue_footbridge` (LOD vertices 9128 / 2500 / 948), placed at 53.4831, -113.5239, datum 667.00 m. **Not compiled into the package and not seen in the sim.**

45 Avenue footbridge over Whitemud Drive (1974): two arched concrete girder spans of 28 m with hoop screens, and a short span at each end.

- The deck line is 0.5 m right of the OSM line, where the LiDAR and the aerial put it.
- Deck level is the LiDAR top less 2.4 m for the screens or top chords.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder depth, pier size and the two short end spans, read by eye from street photos.

## Sim checks for William

- The path ramps where they meet the sim terrain.
- The mesh of the screens is left out; only posts and rails are drawn.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w387` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W387-whitemud-45-avenue-footbridge` and then `python scenery-edmonton-bridges/tools/site_w387.py --sample`.
