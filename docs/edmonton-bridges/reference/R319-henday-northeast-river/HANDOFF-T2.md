# R319 Henday northeast river bridges: Tier 2 handoff

Built 2026-12-14: `scenery-edmonton-bridges/tools/site_r319.py`, model `br_r319_henday_ne` (10,642 polys, one chunk, automatic LODs), placed at the mid-point of the southbound way 103484795 with datum altitude 608.50 m (the 2018 LiDAR water surface here). Built with `build.bat bridges` (exit 0, `_RPTErrors.xml` empty). **Not seen in the sim.**

## What is in the model

- Two four-span plate-girder decks, 67, 85, 85 and 67 m (304 m), weathering-steel (rust) girders, six lines each. Each deck is 21.8 m wide, centred on its OSM way and trimmed evenly to 304 m.
- Southbound (west, way 103484795): four lanes (14.8 m) between 3 m shoulders.
- Northbound (east, way 103484793): three lanes (11.1 m) from a 3 m inside shoulder; the spare 6.7 m is on the outer side.
- Concrete barriers with a steel rail on both edges; light standards every 40 m on the median barrier.
- Piers: two round columns (2.4 m) under a 2.2 m cap. Northbound columns at ±7 m, southbound at -8 and +9 m so the path passes between them.
- The shared-use path (way 424803347): a 4.8 m concrete deck with railings, hung from the southbound girders on rods every 8.5 m. It runs straight between the bare-earth heights at the ends of its way (622.4 m north, 616.4 m south), about 619 m over mid-river.
- Terrain: a flatten polygon at river level under the southbound deck's river run, grass on the banks (`terrain.RIVER`), and the usual exclusion footprint.

## Sourced

- Spans, 304 m, WG, weathering steel, precast deck, clear roadway 20.8 m, skew -13°: Alberta Structure-Export.csv, file 77081-1 and -2.
- Path spans 56.272, 85, 85, 48.428 m and 4.2 m clear: 77081-3. Hung under the southbound girders: COWI.
- Which way is which deck, lane counts: Alberta NBL/SBL descriptions and OSM.
- Two-column piers: 2014 Commons construction photograph (`photos/`).
- Deck tops: quadratic through the 2018 LiDAR first returns, lowered 0.1 m; the residuals are 0.04 to 0.12 m (vehicles excepted).
- Light standards on the median: Mapillary frames, 2018.

## Assumed (flagged)

- Gross width (0.5 m barriers each side), girder depth 3.4 m (85 m / 25), girder count, column size and positions, cap depth.
- Deck ends: trimmed evenly from the OSM way ends, not measured.
- Where the northbound deck's spare width lies (outer side assumed).
- Path height: the line between the two way-end ground heights. Its depth, hanger spacing and railing are assumed. The model does not draw the path's own piers; the path spans' middle piers match the road piers.
- Joints and piers have the published 13 degree skew (added 2026-12-23).

## Sim-side checks for William

- Deck ends against the sim terrain at both banks; the north bank is a steep cut.
- The path: that it reaches the trails at both ends and does not hang in the air or sink into the bank.
- The datum against the sim river; the columns reach the bed.
- The lamp heights and the rust colour from a distance.
