# W343 Whitemud Drive / 17 Street: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_w343.py`, a configuration for `tools/interchange.py`. Model `br_w343_whitemud_17_street` (about 6,000 polygons, 1 chunk, last LOD 948 vertices), placed at 53.4822, -113.3664 with datum altitude 708.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Carries | Span (m) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- |
| WB, EB | 85248-1 | Whitemud Drive over 17 Street | 41 | 5.8 and 6.1 / not published |
| CN WR, CN WB, CN EB, CN ER | 85046-1 | Whitemud Drive and two ramps over CN | 13.9 | 7.2 to 7.5 / 7.1 |

The four railway decks are one structure and meet without a gap. Their abutments run parallel to the track.

**Sourced:** plan from OSM; levels from 2018 LiDAR (median deck tops 0.13 to 0.25 m below the first returns); spans from Alberta; joints of 85248, deck edges, lane lines, barriers and wingwall positions from the 2019 aerial.

**Assumed:** girder count and depth (2.0 and 1.6 m), clearance over 17 Street, the 58 m railway deck width (Alberta: 51.1 m), wingwall heights, 2.5:1 banks on the ramps, no lamps.

17 Street, the track and the ramps west of the model are left to the sim.

## Sim checks for William

- Whether the sim draws its own decks here and doubles up.
- Clear track and clear 17 Street under the decks.
- The wingwalls at the railway: buried in, or standing clear of, the banks.
- Where the roads end, towards H53 in the east and 34 Street in the west.
