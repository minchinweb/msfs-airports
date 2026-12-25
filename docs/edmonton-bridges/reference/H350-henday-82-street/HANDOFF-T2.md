# H350 Henday / 82 Street: Tier 2 handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_h350.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_h350_henday_82_street` (2,261 polygons, 1 chunk, last LOD 948 vertices), placed at 53.6470, -113.4674, datum 684.00 m. The package builds (exit 0). **Not seen in the sim.**

82 Street over both Henday carriageways, between H45 and H46. There are no ramps. One structure (2011) for the road and a wide path on the west side, drawn as two decks side by side. Retaining walls up to 8 m high run along the Henday at both ends.

| Deck | Alberta | Carries | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Soffit clearance (m, model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| N | 85094-1 | Both directions | 40.31, 40.31 | -6.6 to 4.7 | 6.0 / none |
| PATH | 85094-1 | Path | 40.3, 40.3 | -1.3 to 3.2 | 6.1 / none |

- The deck edges are read from the aerial, 15.8 m apart (Alberta: 15.68 m). In the LiDAR the lamp posts blur them.
- The walls end about 25 m beyond the deck, as in the aerial. Their tops and the ground behind them come from the LiDAR.
- The deck joints in the aerial are 94 m apart. They are the ends of the approach slabs, not the 80.6 m spans.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; joints, skews and lane lines from the 2019 City aerial; spans, girder type and widths from the Alberta export. Every road meets its deck without a step.

**Assumed:** Wall thickness (0.5 m) and height above the ground behind (0.6 m). Girder count and depth, column count and size, 4:1 grass slopes, the 5.4 m clearance limit (Alberta publishes none).

## Sim checks for William

- The retaining walls, and where the grass behind them meets the sim terrain.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py h350`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py H350-henday-82-street` and then `python scenery-edmonton-bridges/tools/site_h350.py --sample`.
