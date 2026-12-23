# H282 Henday / Petroleum Way: Tier 2 handoff

Built 2026-12-23: `scenery-edmonton-bridges/tools/site_h282.py`, a configuration for `tools/interchange.py`. Model `br_h282_henday_petroleum_way` (about 3,800 polygons, 1 chunk, last LOD 948 vertices), placed at 53.5587, -113.3444 with datum altitude 665.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Carries | Span (m) | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| N | 77416-2 | Henday northbound and a ramp lane | 29.4 | -25.5 to 7.0 | 7.3 / 6.5 |
| S | 77416-3 | Henday southbound | 29.4 | -10.5 to 7.5 | 7.3 / 7.2 |
| WS | 77416-4 | Highway 16 W-S ramp, joints skewed 10 deg | 29.9 | 7.0 each side | 6.4 / 6.1 |

- N's clearance is taken over the road level under S and WS (668.9 m). The build prints 6.1 m, because the bare-earth LiDAR has false ground under N (670.1 m).
- **Join with H50.** Both Henday roads and the ramp run north to the points where H50's roads end, at the same width and within 0.1 m in level.
- Petroleum Way is not modelled (the sim draws it).

**Sourced:** plan from OSM; levels, deck edges (within 1 m) and the middle of the opening from 2018 LiDAR; spans, skew and widths from the Alberta export. Median deck tops are within 0.11 m of the DSM.

**Assumed:** girder count, girder depth (1.6 m), evenly spaced lane lines, 4:1 slopes, no lamps.

## Sim checks for William

- The joins with H50 at 53.5607 (southbound), 53.5637 (northbound) and 53.5599 (ramp).
- Whether the sim draws its own decks here and doubles up.
- Clear road under all three decks.
