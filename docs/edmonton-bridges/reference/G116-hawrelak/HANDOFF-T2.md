# G116 Mayfair Bridge: model handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_g116.py`, on the shared builder `tools/groat.py`. Model `br_g116_mayfair` (1,045 polygons, 1 chunk, last LOD 950 vertices), placed at 53.532200, -113.538120 with datum altitude 628.40 m. The package builds (exit 0). **Not seen in the sim.**

**Sourced**

- Spans 14.9, 30.6 and 13.6 m, precast concrete, 30.2 m wide at the east end: Alberta file 76535-1.
- Outline, joints, traffic islands, path, barriers and lane lines: read off the current Esri aerial. The deck widens from 30 m at the east joint to 62 m at the west, where three roads leave it.
- Level 635.3 to 635.5 m: the 2018 LiDAR.

**Assumed:** depth 0.85 m, which leaves 5.2 m over Groat Road against the 6.1 m field clearance in the Alberta record (the deck itself is only 5.8 to 6.4 m above the road in the LiDAR); girders 2.6 m apart; two bents of eight round columns.

## Sim checks for William

- The short road ends at the west joint: do they meet the sim's roads?
