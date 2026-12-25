# D115 Highway 28 / Highway 28A: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_d115.py`, a configuration for `tools/interchange.py`. Model `br_d115_highway_28_28a` (about 3,300 polygons, 1 chunk, last LOD 948 vertices), placed at 53.8443, -113.3220 with datum altitude 650.00 m. The package builds (exit 0). **Not seen in the sim.**

One deck, Alberta 76625-1, drawn as a northbound and a southbound half that meet without a gap, so each road leaves the deck on its own line. Soffit clearance 5.7 m (NB) and 5.4 m (SB) in the model, 5.44 m measured.

**Sourced:** plan from OSM; levels, deck edges and ends from NRCan's 1 m mosaic (median deck tops 0.11 to 0.14 m below the first returns); spans, skew, width, girder and column counts from Alberta.

**Derived:** girder depth 1.3 m, from the deck level and the measured clearance.

**Assumed:** the 12.2 m span is at the south-west end (this puts a pier in the Highway 28A median), column size, lane lines, no lamps.

Highway 28A is left to the sim.

## Sim checks for William

- Whether the sim draws its own decks here and doubles up.
- The piers: clear of both carriageways of Highway 28A.
- No gap along the middle of the deck.
