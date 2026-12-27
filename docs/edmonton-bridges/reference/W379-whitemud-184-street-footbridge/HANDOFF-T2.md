# W379 Whitemud / 184 Street footbridge: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w379.py`, built on the shared footbridge builder `tools/footbridge.py`. Model `br_w379_whitemud_184_street_footbridge` (LOD vertices 6088 / 2500 / 948), placed at 53.5122, -113.6392, datum 679.00 m. **Not compiled into the package and not seen in the sim.**

184 Street footbridge over Whitemud Drive (1974): two arched concrete girder spans with hoop screens.

- The deck line is 0.3 m right of the OSM line, where the LiDAR and the aerial put it.
- Deck level is the LiDAR top less 2.4 m for the screens or top chords.
- No street photo shows this bridge. Its form is taken from W387, which Alberta lists with the same type, year and span.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** its form (no photo; the same type and size as W387), pier, girder depth.

## Sim checks for William

- The path ramps where they meet the sim terrain.
- The mesh of the screens is left out; only posts and rails are drawn.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w379` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W379-whitemud-184-street-footbridge` and then `python scenery-edmonton-bridges/tools/site_w379.py --sample`.
