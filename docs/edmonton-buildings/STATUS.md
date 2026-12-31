# Edmonton buildings: status

Package `cardboardgt-scenery-edmonton-buildings`, in the project `scenery-alberta-vfr`. Tall buildings that the sim leaves out, half builds or draws far too low, found by the survey in `docs/edmonton-buildings/tall-buildings/in-sim/`. Build with `.\build.bat alberta-vfr`, which makes all eight packages. Version 1.0.0 (2026-12-30) goes out in the bridges' release zip; see `docs/edmonton-bridges/STATUS.md`.

**State (2026-12-29): built, installed and all 16 models seen in the sim, one picture each (`docs/edmonton-bridges/in-sim/review/edmonton-towers.jpg`; the Hat from six sides in `hat-five-corners.jpg`). They stand where they should; the details were not compared with photos in the sim.**

| Rank | Building | Model | Why |
|---:|---|---|---|
| 1 | Stantec Tower | `edmbld_stantec_tower` | missing |
| 2 | JW Marriott | `edmbld_jw_marriott` | missing |
| 26 | Edmonton Tower | `edmbld_edmonton_tower` | missing |
| 99 | Encore Tower | `edmbld_encore_tower` | missing (a parking lot) |
| 87 | Ultima | `edmbld_ultima` | missing |
| 113 | Enbridge Centre | `edmbld_enbridge_centre` | missing |
| 156, 1181 | Fox Two (with the shared podium) and Fox One | `edmbld_fox_two`, `edmbld_fox_one` | missing |
| not in the survey | Citizen on Jasper | `edmbld_citizen_on_jasper` | missing |
| 7, 15 | Northbank, north and south | `edmbld_northbank_*` | half built |
| 17 | 142 Street / Stony Plain Road | `edmbld_stony_plain_142` | half built |
| 8 | Hat at Five Corners | `edmbld_hat_five_corners` | missing (a 10 m pit) |
| 18 | Grain terminal | `edmbld_grain_terminal` | too low |
| 30, 34 | Strathcona Refinery units (one model) | `edmbld_refinery_units` | too low |
| 36 | 6205 101 Avenue | `edmbld_capilano_6205` | too low |
| 39, 46, 45 | 69 Avenue slabs, north to south | `edmbld_callingwood_*` | too low |
| 40 | O.S. Longman | `edmbld_os_longman` | too low |
| 41, 47 | Meadowlark towers | `edmbld_meadowlark_*` | too low |

Left out on purpose (William, 2026-12-29): the other missing towers on the CYXD approaches (ranks 3, 6, 11, 23, 44).

The Hat's plan comes from the current aerial, its look from 2020 and 2025 street photos, its height from the city's roof data. It has a fixed elevation (`alt`, 662.92 m) and a slab over the sim's pit; the other towers stand on the sim's ground. The red hat on the plaza is a simple likeness.

The Hat stands 1.6 NM from the paved end of runway 30, 75 m right of the centreline on approach. Its roof is 745.7 m (2,447 ft), about 370 ft under a 3 degree path and 475 ft under our coded RNAV 30 path. That approach's 2,400 ft is its height at the threshold, not a minimum: level at 2,400 ft there is below the roof.

## Red obstruction lights (2026-12-29)

The city's lights are in this package; the airport's own lamps are in CYXD (William, 2026-12-29). They are red and show at night only.

- **Which buildings:** those over 90 m (survey height) within 6 km of CYXD, the CARs 601.23 test in `docs/cyxd/obstruction-lighting.md`. Red at night is William's own knowledge; the light by building was not looked up.
- **Our towers** over 90 m have one on each of the four corners of the top (William, 2026-12-29; `corners()`): Stantec, JW Marriott, Edmonton Tower, Encore (not to be confused with Epcor), Ultima, Enbridge Centre, both Foxes, Citizen and Northbank north. They are part of the model (`Site.lamps`).
- **Towers the sim draws:** 21, each with one light-only object (`edmbld_red_light`), listed in `scenery-alberta-vfr/tools/buildings/roof_lights.json`. The altitude there is the sim's own roof, read off photos taken 260 m away, because its roofs are up to 16 m lower than the LiDAR's. If a sim update changes a roof, its light has to be measured again.
- **No light, because the sim has no tower there:** the left-out ranks 3 and 6.
- **Bonnie Doon mast (B264):** one light above the top platform, at 73 m. Its two steady lamps were already there. Set in `site_b264.py` (`red_flashes`).
- **All flash together** (William, 2026-12-29): one rate, 30 a minute (`RATE`). The sim runs lights of the same rate in step, to about 0.1 s, so nothing else is needed.
- **Simplified:** the 21 towers the sim draws itself have one light each, where the real ones should have one on each corner of the roof (William, 2026-12-29).
- **The sim has its own:** steady red roof lights on ATB South, National Bank Centre, Bell Tower and Epcor Tower (at least four, seen up close), and apparently Commerce Place. They are not ours and cannot be made to flash. Ours are the blinking ones.
- **Seen in the sim 2026-12-29:** the 20 lights measured all came on within 0.1 s of each other. Night photo: `docs/edmonton-bridges/in-sim/review/red-lights-night.jpg`.
- **Guesses:** flashing 30 times a minute, the number of lights per roof, and where they stand on it. The pair of red lenses on a forked post copies the one on the old CYXD control tower.

## Encore Tower (rank 99, built 2026-12-29)

At 10180 103 Street NW, where the sim shows a parking lot. `encore()` in `gen_buildings.py`; two red lights on the roof frame.

- **129 m:** the City's development permit 134240188-003 (12 January 2016) raised it from 118.1 m. Edmonton open data, dataset `2ccn-pwtu`.
- **138 m:** [Skyscraper Center](https://www.skyscrapercenter.com/building/encore-tower/29257), to the architectural top, 43 floors. [SkyRise Edmonton](https://edmonton.skyrisecities.com/news/2019/11/43-story-encore-tower-tops) says the steel pergola on the roof brought it to 138 m in November 2019.
- **111 m:** the City's 2019 survey, taken while it was still going up.
- **Use:** pergola top at 138 m. The main roof at about 129 m is an inference: the permit figure is a zoning height, and permit -027 (December 2018) later changed the top feature.
- **Shape:** the plan from OpenStreetMap way 1164576063 and the current Esri aerial; the brick podium, stepped wings, balconies and roof frame from photos by [Dub Architects](https://dubarchitects.ca/encore-tower) and [SkyRise Edmonton](https://edmonton.skyrisecities.com/news/2020/02/encore-tower-nearing-completion). The step heights are read off those photos.

## TELUS Christmas trees (2026-12-29)

Outlines in light bulbs on the south wall of the old TELUS tower (now ATB Place south, 10020 100 Street), as a light-only model on the sim's own building: `telus_trees()`, model `edmbld_telus_trees`. Lit at night all year (William).

- **History:** designed by Slavo Cech for AGT, first lit in December 1988, retired in December 2026 ([Edmonton Journal](https://ca.news.yahoo.com/edmonton-skyline-darkens-digital-telus-194127001.html), [Terry Reith](https://terryreith.substack.com/p/the-grinch-who-stole-edmontons-christmas)).
- **Layout:** four trees: red top right, green, yellow, and a second red at the bottom, with a string of orange bulbs down each corner. Read off the Journal's photo and the skyline photo at [Oilersnation](https://oilersnation.com/news/edmonton-telus-christmas-tree-lights-retired-38-years).
- **Sequence:** William remembers three taking turns, with one or two lit at a time. So the three colours take turns (the two reds together): a 6-second cycle, each colour lit for 3 seconds, each starting 2 seconds after the last. The timing is a guess.
- **Photos:** `docs/edmonton-bridges/in-sim/review/telus-trees-*.jpg` and `encore-tower-day.jpg`.
- **Place:** the sim's wall was measured in the sim (it is where OpenStreetMap has it). If a sim update moves the building, the lights can end up inside it.

## Ultima, Enbridge Centre, Fox One and Two, Citizen on Jasper (2026-12-29)

The five other missing towers over 90 m (William: "Build all five"). None is on a CYXD approach: the nearest to a centreline is Fox Two, 856 m right of the 34 approach, 1.3 NM out, where the approach surface is about 500 m wide each side.

- **Plans:** OpenStreetMap (way numbers in `gen_buildings.py`). **Steps and heights:** the 2018-19 LiDAR for the first four, which fits those plans. Tops: Ultima 113 m, Enbridge 109.6 and 103.6 m, Fox Two 109 m, Fox One 92.9 m.
- **Citizen** is newer than the LiDAR: 107.65 m from the City's plan (LDA19-0164). The Skyscraper Center says 106.4 m and OpenStreetMap 114 m. Its roof and plant room are read off the aerial and photos. The braille lights on its terrace fins are not lit.
- **Look:** photos by [DIALOG](https://dialogdesign.ca/projects/enbridge-centre/) (Enbridge, [Ultima](https://dialogdesign.ca/projects/ultima)), [SkyRise Edmonton](https://edmonton.skyrisecities.com/news/2017/10/metamorphosis-fox-towers.29106) (Foxes), and its [Citizen thread](https://edmonton.skyrisecities.com/forum/threads/edmonton-cnib-redevelopment-106m-32s-one-properties-wallman-architects.24161/page-57). Balcony positions are approximate.
- **Photos in the sim:** `docs/edmonton-bridges/in-sim/review/five-towers-day.jpg` and `five-towers-night.jpg` (four lights counted on Stantec, Enbridge, Citizen and Fox Two; the rest use the same code).
- **Fox models:** as one model of 14,300 vertices the Foxes failed to compile (`CompileMemory failed`, and no `edmbld_fox_towers.gltf` in `_PackageInt/_tempFiles`), although the bridges have models of 60,000. Cause not found; one model per tower builds.

## Tall towers still missing from the sim (looked at 2026-12-29)

| Tower | Place | Height | Survey rank |
|---|---|---|---|
| The Hendrix | 9733 111 Street | 88 m by LiDAR, 104 m published | 11 (left out on purpose) |
| The View | 53.5379, -113.5126 | 76 m, estimated from floors | 23 (left out on purpose) |
| Unnamed, OSM way 1496757962 | 53.5419, -113.5061 | 165 m in OSM for 35 floors, doubtful | 3 (left out on purpose) |
| Unnamed | 53.5402, -113.5108 | 64 m in OSM | 115 |

## Buildings moved from the bridges package (2026-12-28)

21 sites, plus the switched-off Hotel Macdonald (B255): Muttart Conservatory, Holyrood Gardens, the Bonnie Doon ambulance station, TELUS and its mast, the library, McNally school, the pastoral centre, Rossdale plant, five churches, the 84 and 85 Street houses, the cement plant and École Michaëlle-Jean.

- They keep their names, ids and positions. Their code stays in `scenery-alberta-vfr/tools/bridges/site_b*.py`, run by `gen_bridges.py`, which sends the sites in `BUILDINGS` here.
- They are placed by `edmonton-buildings-sites.xml`. `edmonton-buildings.xml` holds the towers. Each generator rewrites only its own file.
- The LRT stations and yards stay in the bridges package, because their tracks run on into its rail lines.

## Temples and stake centres (2026-12-29)

| Code | Building | Package |
|---|---|---|
| B269 | Catholic Pastoral Centre and the whole hilltop: St. Joseph Seminary, Newman Theological College, Villa Vianney, the old house, garages (`hilltop.py`) | Edmonton buildings |
| B281 | Edmonton Alberta Temple | Edmonton buildings |
| B282 | Edmonton Riverbend Stake Centre | Edmonton buildings |
| B283 | Calgary Alberta Temple | Calgary buildings |
| B284 | Calgary Royal Oak Stake Centre | Calgary buildings |
| B285 | Cargill elevator, Ervick (Highways 13 and 21) | Edmonton buildings |
| B286 | Cargill canola crush plant, Camrose | Edmonton buildings |

B269's hilltop was seen in the sim on 2026-12-29 and sits right; the walls of Villa Vianney, the building south of it and the old house are guesses.

B281 to B286 were seen in the sim on 2026-12-29 and sit right. B285 and B286 have no LiDAR: their heights come from Street View and shadows, good to 1 to 2 m. Their parts (bins, legs, galleries) are in `millparts.py`, ready for other elevators.

- The Calgary buildings package is `cardboardgt-scenery-calgary-buildings`, in the same project. It holds only `gen_bridges.py` sites (`CALGARY_BUILDINGS`).
- Sources and guesses are in each `docs/edmonton-bridges/reference/B28x-*/NOTES.md`.
- The night-lit materials `glow_flood`, `glow_wash` and `glow_lamp` took their colours from the wrong part of the palette until 2026-12-29 (B264's mast and B276's spire). Fixed in `bridgelib.py`.

## How it is made

- `scenery-alberta-vfr/tools/buildings/gen_buildings.py` writes the models, textures, placements and exclusion polygons. `scenery-alberta-vfr/tools/buildings/bldlib.py` holds the mesh, texture and glTF code. `scenery-alberta-vfr/tools/buildings/outlines.json` holds the OpenStreetMap outlines, with way ids.
- Walls are single quads with a tiled window texture, so the last LOD stays under 1,000 vertices. Balconies are in the first LOD only.
- Windows light at night with an emissive texture and `ASOBO_material_day_night_switch`.
- `scenery-alberta-vfr/tools/buildings/preview.py` draws the models without the sim. `scenery-alberta-vfr/tools/buildings/check_lidar.py` compares them with LiDAR clips (not in the repo).
- Every site has an exclusion polygon 4 m bigger than the footprint. The refinery's covers the whole shed the sim draws there.

## Sources and guesses

- Heights and steps are from the city's 2018-19 LiDAR. Stantec Tower was not finished then: its 250.8 m top is from OpenStreetMap.
- The LiDAR put some outlines 3 to 9 m from where OpenStreetMap has them (`shift` in the generator).
- The three Callingwood slabs on 69 Avenue share one plan, traced from the current aerial with their places and angles (2026-12-29). Their OpenStreetMap outlines are lopsided and up to 11 m too wide. Seen in the sim (`callingwood-towers.jpg`). The sim's ground picture there leans: its roads sit about 3 to 4 m west of the aerial and its own buildings about 3 to 4 m east (read by eye), so the towers keep the aerial's place, between the two.
- Window patterns and colours are drawn from street photos, not measured. No image is copied into a texture.
- The refinery is a likeness: main racks, columns and structures are where the LiDAR has them, the small equipment is made up.
- The grain terminal's walls were seen only from a distance.
