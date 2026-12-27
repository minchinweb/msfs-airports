# W380 Whitemud / Arrowhead footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w380.py`, built on the shared footbridge builder `tools/footbridge.py`. Model `br_w380_whitemud_arrowhead_footbridge` (LOD vertices 15768 / 2500 / 948), placed at 53.5121, -113.6210, datum 671.00 m. **Not compiled into the package and not seen in the sim.**

Arrowhead footbridge over Whitemud Drive (1986): two box-truss spans of 53 m.

- The deck line is 1.1 m left of the OSM line, where the LiDAR and the aerial put it.
- Deck level is the LiDAR top less 3.1 m for the screens or top chords.
- No street photo shows this bridge. Alberta lists a through truss; the regular top struts show in the aerial.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** truss depth, panels and colour (no photo; Alberta says through truss), the pier bent.

## Sim checks for William

- The path ramps where they meet the sim terrain.
- The mesh of the screens is left out; only posts and rails are drawn.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w380` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W380-whitemud-arrowhead-footbridge` and then `python scenery-edmonton-bridges/tools/site_w380.py --sample`.
