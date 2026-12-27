# W384 Whitemud / Laurier footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w384.py`, built on the shared footbridge builder `tools/footbridge.py`. Model `br_w384_whitemud_laurier_footbridge` (LOD vertices 17624 / 10000 / 2500 / 948), placed at 53.5106, -113.5688, datum 646.00 m. **Not compiled into the package and not seen in the sim.**

Laurier footbridge over Whitemud Drive (1959): a three-span steel deck truss, deeper at the piers, painted pink, with hoop screens.

- The deck line is 0.3 m left of the OSM line, where the LiDAR and the aerial put it.
- Deck level is the LiDAR top less 2.4 m for the screens or top chords.
- The deck falls about 1.7 m from the north-east end and then runs level.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** truss depth and panels, read by eye from street photos, and the west end, which trees hide (the deck runs 8 m past the OSM line to the hillside, where the steps start).

## Sim checks for William

- The path ramps where they meet the sim terrain.
- The mesh of the screens is left out; only posts and rails are drawn.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w384` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W384-whitemud-laurier-footbridge` and then `python scenery-edmonton-bridges/tools/site_w384.py --sample`.
