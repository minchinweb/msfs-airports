# R321 handoff (model)

Modelled 2026-12-14 by `scenery-edmonton-bridges/tools/site_r321.py`. Model `br_r321_hwy15_fort_sask`, 13,896 polys, one chunk. The package builds (exit 0, `_RPTErrors.xml` empty). **Not seen in the sim.**

## What is there

- **74452-1, 1957 (way 174950733, north-westbound).** 8 spans, 353.8 m, centred on the way: 18.3 m rolled-beam end spans and six Pratt deck-truss spans (48.8, 48.8, 61, 61, 48.8, 48.8). Two truss planes at ±3.8 m, 6.5 m deep, under 1.0 m stringers and an 11.3 m deck. Round-nosed concrete wall piers. The deck top is a quadratic fitted to the 2018 DSM: 620.0 m at each end, with a 620.8 m crest.
- **74452-2, 2022 (way 685010204, south-eastbound).** 5 spans from the SE end (47, 59, 70, 95, 66 m, 337 m). Five weathering-steel girder lines, 3.6 m deep, under a 14.15 m deck. Each pier is two rectangular columns (at t −6.3 and +3.5) under a cap. The deck follows the old deck's grade.
- **74452-3, 2023 path (way 1187907637).** A 4.8 m concrete deck with railings. It runs straight between the 2018 ground heights at the two ends of its way: 607.6 m at the SE end, 604.3 m at the NW end. Rust hangers every 8.5 m run up to the twin's girders, 9 to 12 m above. The path sits 2.5 to 2.9 m toward the old bridge from the twin's centreline and passes between the twin's columns.
- Datum 599.90 m, the 2018 water surface. `terrain.RIVER` has R321 on way 174950733.

## Assumed (not published)

- The last three spans of the 1957 bridge. They are inferred from the nominal length; see NOTES.md.
- The DT and RB span types, read as a deck truss and rolled beams.
- The truss spacing, depth, panelling and colour (dark grey).
- The 1957 pier shape.
- The twin's grade, which is copied from the old deck. The 2018 LiDAR predates the twin.
- The twin's girder depth and count, column positions and cap.
- How the path hangs: the hanger spacing, and whether brackets on the piers carry it. Its height is set by the ground at its mapped ends, not by any source.
- No lamps: none were checked.

## To check in the sim or against photos

1. Whether the 1957 bridge really is a deck truss, and its colour. A photo would settle this; none was read this session.
2. The twin's deck height against the old deck.
3. The path's height and how it hangs. The ends of the mapped path way set its height, and its hangers come out 9 to 12 m long. If photos show it just under the girders, raise it and shorten the way ends to ramps.
4. Where the path meets the trails on the banks.
