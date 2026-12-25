# G347 Groat Road over Victoria Park Road: model handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_g347.py`, on the shared builder `tools/groat.py`. Model `br_g347_victoria_park` (626 polygons, 1 chunk, last LOD 948 vertices), placed at 53.539926, -113.538096 with datum altitude 626.20 m. The package builds (exit 0). **Not seen in the sim.**

This bridge was not in the inventory. It is the "Groat Road bridge over Victoria Park Road" in Graham's contract, 200 m north of the river, and G347 is a new code. Its survey and OSM lines are kept in this folder.

**Sourced**

- Spans 9.4, 13.7 and 9.4 m, 6 degree skew, 16.8 m wide, concrete slab, 1955: Alberta file 74281-1.
- Curve: midway between the two OSM carriageways (ways 25601739 and 25601743).
- Barriers, lines and lamps: the current Esri aerial.
- Level and the 6 % crossfall, down to the west: the 2018 LiDAR.

**Assumed:** slab 0.65 m thick; two bents of four round columns.

## Sim checks for William

- Do the curved approaches meet the sim's road?
