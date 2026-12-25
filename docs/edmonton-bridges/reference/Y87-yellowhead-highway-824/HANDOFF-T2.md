# Y87 Highway 16 / Highway 824: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_y87.py`, a configuration for `tools/interchange.py`. Model `br_y87_yellowhead_highway_824` (about 1,700 polygons, 1 chunk, last LOD 948 vertices), placed at 53.5700, -113.1479 with datum altitude 697.00 m. The package builds (exit 0). **Not seen in the sim.**

One two-lane deck, Alberta 76159-1, spans 29 + 16.2 + 29 m. Soffit clearance 5.2 m in the model, 5.36 m measured.

**Sourced:** plan from OSM; levels, deck edges and ends from 2018 LiDAR (median deck top 0.12 m below the first returns); spans, width, girder and leg counts from Alberta; the direction the legs lean from Mapillary.

**Derived:** girder depth 1.0 m, from the deck level and the measured clearance.

**Assumed:** how far the legs lean (0.4 m per metre) and their size, that they meet the girders at the published span lengths, lane lines, no lamps.

Highway 16 and its ramps are left to the sim.

## Sim checks for William

- Whether the sim draws its own deck here and doubles up.
- The pier legs: clear of both carriageways of Highway 16, and the lean looks right.
