# 2FA2 / Monroe Airpark: status

**FlightSim.to (2026-12-30):** not uploaded. Page text: [flightsim-to.md](flightsim-to.md). Pictures: 4 in `in-sim/listing/`. What is left: [flightsim-to-checklist.md](flightsim-to-checklist.md).

Project: `airport-2fa2/airport-2FA2-Monroe-Airpark.xml` (package `cardboardgt-airport-2fa2-belleview`). Build: `.\build.bat 2fa2` (sim closed; see CLAUDE.md build notes).

## 2026-12-27: moved out of the repo root, prepared for release as 1.0.0
- Was `minchinweb-airport-2fa2-belleview` 0.1.2, in the root. Version 0.1.2 was zipped in March 2025; no public release was found on GitHub, or by a web search of FlightSim.to.
- `magvar` was 353.73, which is 6.27 degrees EAST (the SDK: positive is west). Now 6.27. The stock value at Ocala (KOCF) is 6.18 west.
- `deleteAllStarts` is on. The stock airport's starts for 18 and 36 (about 170 m apart, just south of 09/27) were left behind, without a runway. No current listing has a north-south runway; old FAA records, charts and aerials were not checked.
- Checked against the FAA data in AirNav (effective 2026-12-24): one turf runway 9/27, 4000 x 65 ft, 500 ft displaced threshold on 27 only, 75 ft, private, unlighted windsock, no lights. No CTAF is published. OCF and INF weather frequencies as in the XML.

### Humps on both approaches (2026-12-27, reported by William, seen in the sim)
- The sim's ground had the tree tops in it: rock-like humps to about 149 ft (USGS bare ground there: 57 to 69 ft) from 90 m past the west end, and 130 to 160 ft past the east end beside and on the centreline.
- Fix: the polygon `2fa2-poly-no-tree-humps` (2.6 km by 0.7 km) with `ExcludeSecondaryHeightmap`, on the guess that the humps are in the sim's streamed detail layer. It changes no heights and keeps the trees.
- **Only partly works** (sim, 2026-12-27). Ground on the centreline: 700 m west of the runway's middle 136 ft before, 75 now (USGS 67); 900 m west 149, now 145 (USGS 57); 1,100 m east 160, now 154 (USGS 77). Since then: a `<Rectangle>` with a USGS height profile on each approach (400 m wide, 650 to 1,200 m from the runway's middle; median across the strip, within about 10 ft of the ground).
- **Fixed** (seen in the sim the same day): those rectangles did nothing until they got `surface="{47D48287-3ADE-4FC5-8BEC-B6B36901E612}"` and `forceElevation="TRUE"`. Now 900 m west is 60 ft, 700 m west 73 and 1,100 m east 89, and the woods on both approaches stand on level ground.
- Real trees stand about 90 m past both ends (aerial), so they stay.
- Also checked in the sim: starts 09, 27 and Parking 1 to 5 only, no 18/36; headings 096 and 276.

## Released as `2fa2/v1.0.0` (2026-12-27)
- The zip is the sim's own Build & Export (Community publishing): 0 errors, 0 warnings, same contents as the `build.bat` build.
- Loaded from a zip of the `build.bat` build, with our other scenery off: one runway 9/27, starts 9 and 27, five stands.

## Still to do
- A new header picture could be `in-sim/v1.0.0-runway.jpg` (no labels). The README header and the thumbnail are from March 2025, and the header shows the airport label.
- FlightSim.to page.
