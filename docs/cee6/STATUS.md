# CEE6 / Twin Island Airpark: status

**FlightSim.to (2026-12-30):** not uploaded. Page text: [flightsim-to.md](flightsim-to.md). Pictures: 7 in `in-sim/listing/`. What is left: [flightsim-to-checklist.md](flightsim-to-checklist.md).

Project: `airport-cee6/airport-CEE6-twin-island-airpark.xml` (package `cardboardgt-airport-cee6-twin-island`, v1.0.3). Build: `.\build.bat cee6` (sim closed; see CLAUDE.md build notes).

First built in worktree `D:\Code\msfs-airports-cee6` (branch `cee6`), then put on `master`. `Packages/` is not in git, so build once in any other checkout.

## 2026-12-27: pre-release checks in the sim, all passed

- Both runway directions rolled at 50 kt: steepest 0.9 %, no trees or objects in the way. Braking on snow (surface condition 3) is as good as on asphalt: 0.16 and 0.24 g at 60 % and 75 % pedal, no sliding, so the snow worry below did not come true. The runway does turn white in winter.
- RNAV-A, RNAV-B and NDB-C stepped through at their altitudes: at least 615 ft above the ground at the MDA. BQ tunes on the Cessna 152's ADF, needle on the station.
- Runway, cones and buildings line up with the sim's cleared strip, road and lots; buildings sit on the ground (July view).
- 15 stands: none overlap, all connect to the runway (checked in the XML). There is no tower, so no ATC taxi route to test.
- **v1.0.3 released on GitHub 2026-12-30** (tag `cee6/v1.0.3`; city is Edmonton, not Sherwood Park), zip made from the `build.bat -rebuild` output, not Build & Export. Build & Export was run on the same build afterwards: 0 errors, 0 warnings, same contents. The airport was not looked at in the sim.
- **v1.0.2 released on GitHub 2026-12-30** (tag `cee6/v1.0.2`; BQ moved 170 m south to match CYED 1.1.1), zip from Build & Export. NDB-C was not flown again.
- **v1.0.1 released on GitHub 2026-12-27** (tag `cee6/v1.0.1`; names NDB-C's BQ transition, blank in 1.0.0; seen in the EFB), zip from Build & Export. FlightSim.to upload not done.

## 2026-12-26: H28's mown grass, red cones, night lights. Built and seen in the sim 2026-12-27

Built with the sim closed (exit 0). In the sim: matt striped grass, stripes along the runway; red corner cones; four white lights at the corners at night; both approaches and 15 stands listed; no trees on the runway. Header picture: `in-sim/v0.1.0/`. Not checked: snow and braking, flying the approaches, taxi routes. The list was:
- the runway is matt striped grass, and which way the stripes run;
- the corner cone of each L is red, with a small lamp on top;
- at night, four steady warm-white lights mark the runway's corners. Brightness is a guess: `NIGHT_LIGHTS` in `gen_cee6.py`.

## 2026-12-24: first version. Builds (exit 0); NOT yet seen in the sim

Everything is generated; do not edit `CEE6.xml` by hand, and do not save from the Scenery Editor (it drops the approaches, seen on H28).

    python -I airport-cee6/tools/gen_buildings.py   # palette, 24 building models
    python -I airport-cee6/tools/gen_cee6.py        # cones and CEE6.xml

`cee6.py` holds the local frame (metres east/north of the sim's default runway centre) and the runway figures. The model writer is H28's `gen_port.Mesh`, imported, so a change there reaches CEE6.

### Check in the sim first
1. **Snow and braking on the runway.** See below: the main reason for the project, and unsolved.
2. RNAV A and RNAV B are listed and load.
3. No trees on the runway or in the climb-outs; no default buildings poking through ours.
4. The marker, runway numbers (06/24) and the taxi routes from parking. Whether the AI/ATC taxi route works from every lot.
5. The runway, lane, driveways and buildings line up with the sim's aerial and roads (see the end of Sources).
6. Buildings sit on the ground (walls run 1.2 m below it).

### Runway
- OSM centreline, which follows the mown strip on the imagery: 77.07 true, centre 53.471226, -113.155429. The sim default is 78.19 true and about 14 m off. Published size, 2,900 x 100 ft. Altitude 735.8 m; `applyFlatten` is off, so it follows the terrain (LiDAR: 735.8 to 737.9 m, rising to the east).
- Cones: an L of three 1.2 m cones at each corner, 1.5 m outside the edge: the corner one red with a night light on top, the other two white with black tops. One model per runway end, because the sim stops drawing small lone models a few hundred metres out (H28). Not there in real life.
- Windsock position is assumed.

### Runway surface, snow and braking
- 2026-12-26: the runway uses H28's material layers: stock grass, then the striped mown grass `{322DE917-E25D-4AD8-BFBB-4D5F4D259413}`, with `groundMerging` on as there.
- The first version used our own `cee6_turf` (dark grass typed `ASPHALT`, to try to keep snow off). In the sim it came up shinier than water (William, 2026-12-26). The cause was not looked into. Its generator, textures and material are removed; they are in git at `3508950`.
- So snow is unsolved again: expect this stock grass to snow over in winter, with poor braking. The SDK has no "no snow" switch for ground (`NoSnow` is only for placed models). Turn snow cover off in the sim's weather settings for that flight, or test a projected mesh.

### Trees
One polygon: 45 m either side of the runway, widening to 75 m at 500 m past each end (vegetation 0, buildings and power lines off). LiDAR shows real trees of 10 to 24 m there. More polygons cover the taxi routes and building footprints; the lots keep their other trees.

### Approaches (fictional)
- RNAV A from the west (063 magnetic) and RNAV B from the east (243). Letters are sequential for circling-only procedures, not tied to a runway: either can be used to circle to 06 or 24.
- NDB-C from Namao's BQ (242 kHz, copied from the CYED package; moved 170 m south on 2026-12-30, released in v1.0.2; signal only, the model is in CYED): 145 true, 8.6 NM, BQ at 3,500 ft, same MDA, missed left to BQ at 4,000.
- **`<Approach heading>` is TRUE** (2026-12-27): RNAV-A and -B were magnetic, 13.6 degrees off. The sim's own approaches at PANC, PAFA, PABE, KGEG and KBGR (no add-on installed) hold the true heading: 48 of 51 are within a degree of the runway, none near magnetic (SimConnect `FAF_HEADING`). Microsoft and Asobo airport packages (KSEA, KLAX, KJAC, KJFK, NZRO, NZGS, YBHI) agree: 92 of 112 true, none magnetic, as does the SDK's KBOS sample. The legs' `magneticCourse` and an `<Ils heading>` stay magnetic.
- A and B: IF 10 NM at 4,000 ft, FAF 5 NM at 3,800, MAP over the field, MDA 3,000 (586 ft above the runway). Missed: climb on course to 4,000, back to the IF, hold.
- MDA basis: highest ground within 1.7 NM 2,531 ft (NRCan 1 m DTM), plus 25 m of trees, plus 300 ft. OSM has a tower of unknown height 2.9 NM east, 0.4 NM off the final course for B, and a 200 m mast 6.4 NM west, 1 NM off course, well under the 3,800 ft there.

### Buildings and taxi routes
- 24 models: footprints from OSM, heights from 2018 LiDAR, colours and doors from the imagery and April 2026 Street View. Keys are the last three digits of the OSM way.
- Walls guessed (hidden from the lane, or only partly visible): b150, b149, b145, b143, b144, b140, b137, b900, b901, and the backs of all houses. Hangar doors on b144, b143, b148, b151 are where the imagery shows rails.
- b061, the double garage beside b154, is newer than OSM and the imagery. Placed from two Street View frames, +-3 m.
- 15 parking spots, one or more per lot: runway, mown lane, the airpark's paved lane, then each driveway. Paths are not drawn; the aerial shows them. The two sheds on the south fence and house b146 have none.
- The houses on the north side of the strip are left to the sim.

### Sources
OpenStreetMap contributors (ODbL); NRCan HRDEM LiDAR (Open Government Licence - Canada); Esri World Imagery and Google Street View for reference only (no images kept in the repo). `fetch_esri.py` and `fetch_lidar.py` refetch the ignored clips.

`fetch_esri.py` asks for Web Mercator with square pixels. Asking for lat/lon with a box whose shape does not match the image makes the server pad it silently, which moves everything.

CEE6 is placed from OSM and Esri positions, not from the sim's own aerial and roads. H28 was shifted to match those as they appear in the sim (William, 2026-12-24), so check here too: if the runway, driveways or buildings sit off the sim's aerial, shift `LAT0`/`LON0` in `cee6.py` and re-run the generators.
