# R304 Groat Bridge: model handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_r304.py`, on the shared builder `tools/groat.py`. Model `br_r304_groat` (5,707 polygons, 1 chunk, last LOD 950 vertices), placed at 53.536826, -113.538839 with datum altitude 616.31 m. The package builds (exit 0). **Not seen in the sim.**

**Sourced**

- Spans 33.5, 5 x 44.5 and 33.5 m (289.5 m), 9 degree skew: Alberta `Structure-Export.csv`, file 74030-1.
- Joints, barriers, path, lanes and median lamps: the current Esri aerial, rectified on the bridge line. The joints are 290 m apart on the axis. The lamps stand over the piers, and so do the pier tabs in the 2019 aerial.
- Section, west to east: parapet, two southbound lanes, median barrier, two northbound lanes, barrier, 4.3 m path, parapet. 21.6 m overall.
- Deck level: 632.0 m at mid-river, 631.4 m at the ends, from the 2018 LiDAR.
- Girder depth, 1.3 m at mid-span and 2.4 m at the piers: scaled from the September 2026 photograph.

**Assumed**

- The new deck keeps the old deck's level (the LiDAR predates the 2018 to 2020 rebuild).
- Seven girder lines; pier walls 16 m long and 2.1 m thick at the top.
- The new base collars are on the second, third and fourth piers from the south. Three piers have them, but no source says which.

The published 315 m is longer than the joints. The earlier reading of 314 m, with the ends 12 m beyond the OSM way, was wrong; `OPEN-QUESTIONS.md` and `AERIAL-READINGS.md` are corrected.

The river flatten polygon that stood in for the bridge now comes from the model's own footprint.

## Sim checks for William

- Is the ground under the span at river level, with no strip of land left?
- Do the approaches meet the sim's road at both ends?
