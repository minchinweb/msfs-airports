# T133 Stony Plain Road over Groat Road: model handoff

Built 2026-12-25: `scenery-edmonton-bridges/tools/site_t133.py`, on the shared builder `tools/groat.py`. Model `br_t133_stony_plain` (7,347 polygons, 1 chunk, last LOD 948 vertices), placed at 53.547849, -113.545925 with datum altitude 656.20 m. The package builds (exit 0). **Not seen in the sim.**

**Sourced**

- The finished deck: the current Esri aerial, rectified on the line midway between the OSM tracks. It shows the abutment lines, barriers, track slab, walks and lamps.
- Span 47.7 m on the axis. The EIA has the new span about 8 m shorter than the old 55.8 m bridge (three spans of 18.6 m, Alberta 01687-1), which gives 47.8 m. The agreement's minimum is 46 m.
- Section, north to south: walk, barrier, westbound lane, barrier, two tracks, barrier, eastbound lane, barrier, path. 27.5 m overall in the aerial, against 25.4 m in the reference design.
- Level: that of the old road in the 2018 LiDAR, which the EIA says is kept.
- Haunched steel girders on integral abutments, at least 6 m clear: the EIA and the agreement. The model has 6.7 m or more.

**Assumed:** nine girders, 2.2 m deep at the abutments and 1.6 m at mid-span.

**Left out:** the overhead line. Its poles were not up in the aerial.
