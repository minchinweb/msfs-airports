# Edmonton bridges status

Last updated: 2026-12-29 (in-sim review finished, see the first section. 2026-12-27: 67 more sites modelled and compiled; Q96 rebuilt. 2026-12-26: B378 Cement Plant, R298/R299, H36, all of Whitemud Drive, Q96 and R297 modelled, not compiled. 2026-12-25: 27 north-side bridges added to the inventory, not modelled; H348, Q349 and H350 built; the Groat Road complex built: R304, G347, G116, G117, Z125, T133 and G119. 2026-12-24: H40 to H46, D114, Q102, Q346 and Q103 built: the north Henday; W343, Y87 and D115 built; R322, the CN bridge west of Scotford, built; H281, H51, H49, H48 and H47 built: the east Henday is complete from Highway 14 to Manning Drive. 2026-12-23: H38 and H282 built and H50's deck edges corrected; renumbered, skews and approaches fixed, Y66 and Y80 compiled. 2026-12-21: R323 Vinca, T135 Henday LRT arches, T131 87 Avenue guideway and H37 with T132 built; the inventories were extended and the POI markers renumbered; see the 2026-12-21 sections. M112 and H53 built; see the 2026-12-15 sections. On 2026-12-14, H50 and Y82 to Y85 built: Highway 16 from the river to Bremner; H54, L113, R319, R312 with C120 to C123, and R321 built; see the 2026-12-14 sections). Package: `scenery-edmonton-bridges/` (project `scenery-edmonton-bridges.xml`, definition `PackageDefinitions/cardboardgt-scenery-edmonton-bridges.xml`, version 0.1.0).

## 2026-12-29 where it stands

- **In-sim review finished:** 946 of 946 sites seen and right in MSFS 2024 ([IN-SIM-REVIEW.md](IN-SIM-REVIEW.md)).
- **Last faults fixed:** N260, P149, F256, Y78, Z421 and Z1021. Z1021 now has both Crowchild Trail decks, and its joins with the sim's ramps are tidied.
- **Dropped:** R285, whose track is long gone. R284 stays, because it was already built.
- **Left to the sim on purpose:** downtown Calgary's five landmark bridges and the Crowchild ramps at the Bow ([plain-bridges.md](plain-bridges.md), [calgary-queue.md](calgary-queue.md)), and the Lethbridge Viaduct.
- **Small leftovers, accepted:** pale scraps beside Z1021's south ramp and the colour change where its decks meet the sim's road. The height of P149's pedway is assumed.
- **Still open:** the freeway surface where the sim's imagery is older than the road, with the bridges hidden there (item 5 of [calgary-queue.md](calgary-queue.md)).

## 2026-12-30 one project, eight packages

All bridge and building packages are now built by one project, `scenery-alberta-vfr/scenery-alberta-vfr.xml`, with `build.bat alberta-vfr`. They still come out as eight folders under their old names, so an update replaces what people have installed. The map markers stay a project of their own (`scenery-edmonton-bridges-poi`, `build.bat bridges-poi`).

| Was | Now |
| --- | --- |
| `scenery-edmonton-bridges/tools/` | `scenery-alberta-vfr/tools/bridges/` |
| `scenery-edmonton-buildings/tools/` | `scenery-alberta-vfr/tools/buildings/` |
| `scenery-<old name>/PackageSources/modelLib/` | `scenery-alberta-vfr/PackageSources/<area>-<bridges or buildings>/modelLib/` |
| `scenery-<old name>/PackageSources/Scenery/<area>/` | `scenery-alberta-vfr/PackageSources/<area>-<bridges or buildings>/Scenery/` |
| `scenery-edmonton-bridges/README.md`, `SITES.md` | `scenery-alberta-vfr/` |

- **Checked:** every BGL and texture is byte-identical to the 1.0.0 build. `gen_buildings.py`, and `gen_bridges.py` for four sites, gave back the committed files unchanged.
- **Build & Export (2026-12-30):** all eight packages pass the sim's validation, 0 errors, 0 warnings. It writes eight zips, so the one release zip still comes from `tools/release_zip.py`.
- **Older notes:** the dated sections below and the `reference/*/HANDOFF-T2.md` files keep the old paths and build names.
- **`GENERATOR`** in `bridgelib.py` and `bldlib.py` keeps the old path on purpose. It is written into every model, so changing it would change thousands of files.

## 2026-12-30 release 1.0.0 on GitHub

- **Name:** Edmonton and Alberta VFR Bridges and Landmarks (William, 2026-12-30).
- **Eight packages at 1.0.0:** the six bridge packages below and both building packages. Each has its own release note and a header picture taken in the sim.
- **One zip:** `python -I tools/release_zip.py` checks every built package (version, release note, header, `layout.json` against the files) and writes `_build/cardboardgt-scenery-edmonton-alberta-vfr-bridges-and-landmarks-v1.0.0.zip`. A new package goes into its `PACKAGES`.
- **Site list with coordinates:** `scenery-alberta-vfr/SITES.md`, written by `tools/site_list.py` from the placed scenery. Run it again when sites change.
- **Page text:** [flightsim-to.md](flightsim-to.md); the readme is `scenery-alberta-vfr/README.md`. **Pictures for the page:** 18 in `in-sim/v1.0.0/listing/`, 1940 x 1091 (FlightSim.to takes 18 at most, 5 MB each). The two night ones are the brightest of 2.4 s, so all the flashing lights show.
- **Taking pictures:** after a jump to another part of Alberta, wait 35 s. At 20 s the Mintlaw trestle and the Entwistle bridge had not loaded.
- **Published 2026-12-30:** tag and release `bridges/v1.0.0`, one for all eight packages.
- **Not done:** FlightSim.to upload, a test from an empty Community folder.

## 2026-12-28 split into four packages

They ship in one zip and are installed as four folders; none needs another. The line is `SPLIT_KM`, 85 km, in `scenery-alberta-vfr/tools/bridges/gen_bridges.py`: no site lies 83 to 88 km from CYXD, nor 76 to 99 km from CYYC.

| Name in `gen_bridges.py` | Package | Holds | Sites |
| --- | --- | --- | --- |
| `edmonton` | `cardboardgt-scenery-edmonton-bridges` | within 85 km of CYXD | 585 |
| `calgary` | `cardboardgt-scenery-calgary-bridges` | within 85 km of CYYC (19 more are hidden) | 273 |
| `red-deer` | `cardboardgt-scenery-red-deer-bridges` | within 85 km of CYQF, less what Edmonton (2) and Calgary (5) already hold | 33 |
| `lethbridge` | `cardboardgt-scenery-lethbridge-bridges` | within 85 km of CYQL | 2 |
| `grande-prairie` | `cardboardgt-scenery-grande-prairie-bridges` | within 85 km of CYQU | 3 |
| `alberta` | `cardboardgt-scenery-alberta-bridges` | everything else | 34 |

- **One set of tools:** `gen_bridges.py` and `placements.json` stay in `scenery-alberta-vfr/tools/bridges` and write them all. A new site goes to its package by its position.
- **Checked:** the four placement files together hold exactly what the single one did (2,439 objects and polygons). All built 2026-12-29; the site counts are from that day.
- **Lethbridge and Grande Prairie** were added 2026-12-29 for the long trestles ([trestles-alberta.md](trestles-alberta.md)). The Lethbridge Viaduct is left to the sim on purpose.
- **Not made yet, because no bridge falls in it:** Fort McMurray (CYMM), 85 km. It is listed in `FUTURE` in `gen_bridges.py`, which prints a NOTE when a site lands in one; until its package exists, that site goes to Alberta.
- **Adding a package** (in `scenery-alberta-vfr`): copy the red-deer definition (`PackageDefinitions/cardboardgt-scenery-red-deer-bridges.xml` and its folder) under the new name and change the names inside; make `PackageSources/<area>-bridges/` with an empty scenery XML in `Scenery/` and a `modelLib/texture/`; list the definition in `scenery-alberta-vfr.xml`; move the area from `FUTURE` into `PACKAGES`, before `alberta`; `git mv` the model folders of any sites that change package; run `gen_bridges.py`; add it to the table above; build; link it into the Community folder; add it to `PACKAGES` in `tools/release_zip.py` and `tools/site_list.py`.
- **Map markers** (`scenery-edmonton-bridges-poi`) stay out of the release.
- **Buildings moved out (2026-12-28):** the B sites other than the LRT yards are now in the Edmonton buildings package; see `docs/edmonton-buildings/STATUS.md`. `gen_bridges.py` still makes them (`BUILDINGS`).
- **B255 Hotel Macdonald is not placed:** its model is still switched off in `ORDER`, but the unused model is compiled into the buildings package.
- **Fixed 2026-12-28:** night-lit models had holes for their unlit windows (B263, B264, B265, B269, B277, B278, B280), because `bridgelib` dropped panes that CYXD's mesh code tags `glass`.

## 2026-12-28 every bridge within 75 km, Highway 2 to Calgary, and 84 Street

**Generated and checked, not compiled, not seen in the sim.** Close the sim, then build `bridges`, `scenery-edmonton-bridges-poi`, `cyxd` and `h28`.

- **270 bridges,** Z509 to Z779 (no Z757, a truck scale), from one table and one builder. The lists, what was left out and why, and what is assumed: [plain-bridges.md](plain-bridges.md).
- **Entwistle:** Highway 16 is one deck there, not twins (Z774). Highway 16A beside it is Z775.
- **84 Street, east side, 98 to 106 Avenue:** all houses (`tools/houses84.py`) and the school, B508. 10215 is demolished and left out.
- **B266 is now the code of every house on 84 and 85 Street.** B413 to B415 are retired.
- **Smallest versions:** 11 older models had no version under 1,000 vertices. Fixed: B265, B269, B277, B278, four at CYXD, three at H28.
- **Check first in the sim:** Z655 Genesee Bridge and Z774 (their piers stand on the river bed), the 80 bridges with no LiDAR, and the decks marked "height assumed".

## 2026-12-27 bridges at Ardrossan, and a check of the railway lines

L416, Z417, Z418 and Z419 are modelled: three CN bridges between Highway 21 and Ardrossan, and Main Street in Ardrossan. Compiled 2026-12-27, not seen in the sim.

The railway lines to Tofield, Fort Saskatchewan and Highway 16, and Camrose were then checked against OpenStreetMap, the Alberta bridge export and `placements.json`. Every crossing found there that we did not have is now modelled, as 420 to 442. Generated and checked, compiled 2026-12-27, not seen in the sim.

| Code | Structure | Alberta |
| --- | --- | --- |
| Y420 | CN over Highway 16, Bremner | 73615-1 |
| Z421 | CN yard over 97 Street | 74850-1, 82076-1, 82076-2 |
| Z422 | Range Road 231 over CN | 85425-1 |
| Z423 | Range Road 224 over CN | 72009-1 |
| Z424 | Baseline Road over CN | 77288-1, 78595-1 |
| Z425 | CN bridge east of Fort Saskatchewan | none |
| M427 | Highway 15 and CN over Beaverhill Creek | 73772-1 (the road) |
| Z428 | CN over Irvine Creek | none |
| Z429 | CN bridge northwest of Camrose | none |
| Z430 | CN bridge north of Camrose | none |
| Z431 | CN over 48 Avenue, Camrose | 78719-1 |
| Z432 | CN over 50 Street, Camrose | 73911-1 |
| Z433 | Camrose Drive over CN, and the CN trestle | 80600-1 |
| Z434 | CN over Stoney Creek, Camrose 1 | none |
| Z435 | CN over Stoney Creek, Camrose 2 | none |
| Z436 | CN over Stoney Creek, Camrose 3 | none |
| Z437 | CN over Stoney Creek, Camrose 4 | none |
| Z438 | CN over Stoney Creek, Camrose 5 | none |
| Z439 | CN over Stoney Creek, Camrose 6 | none |
| Z440 | CPKC bridge at Gwynne, west | none |
| Z441 | CPKC bridge at Gwynne, east | none |
| Z442 | Highway 13 over CPKC, Bittern Lake | 76720-1 |

- **Z426 is not a bridge:** Street View shows a small concrete box culvert southeast of Lamont. Not modelled.
- **Z422 is a road over the railway,** not CN over the road as first listed.
- **Mostly assumed:** Z428, Z429, Z430 and Z434 to Z439 have no record and no ground photograph. Their length, level and width come from the LiDAR; the type and spacing of the supports are assumed. Z440 and Z441 have no LiDAR either.
- **Z440 to Z442 stand on the sim's own ground** (`gen_bridges.ON_GROUND`). Check their far ends first.
- **New shared code:** `tools/trestle.py` (timber trestles), and the options `off`, `over` and `draw` in `tools/interchange.py`.

The lines south to Wetaskiwin, southwest to Breton and west to Seba Beach were checked the same way, with three more crossings near Edmonton. Built as 443 to 468 without 453. Generated and checked, compiled 2026-12-27, not seen in the sim.

| Code | Structure | Alberta |
| --- | --- | --- |
| Z443 | CPKC over 63 Avenue | 76852-1, 76852-2 |
| Z444 | CPKC over 13 Avenue | 85134-1 |
| Z445 | CPKC over Blackmud Creek | none |
| Z446 | CPKC over Pipestone Creek, Millet | none |
| Z447 | CPKC over Bigstone Creek | none |
| Z448 | Highway 13 over CPKC, Wetaskiwin | 76719-1 |
| Z449 | CPKC over Whitemud Creek | none |
| Z450 | CPKC bridge east of Calmar | none |
| Z451 | CPKC over Conjuring Creek | none |
| Z452 | CPKC bridge west of Calmar | none |
| Z454 | Former railway bridge at Sunnybrook Creek | none |
| Z455 | Former railway bridge near Breton | none |
| Z456 | CN over 127 Street | 75375-1 |
| Z457 | CN over St. Albert Trail | 76225-1 |
| H458 | CN over Anthony Henday Drive | 85050-1 |
| Z459 | Highway 770 over CN, Carvel | 76913-1 |
| Z460 | CN over Mink Creek | none |
| Z461 | CN bridge at Wabamun, east | none |
| Z462 | CN bridge at Wabamun, west | none |
| Z463 | CN at 51 Avenue, Wabamun | none |
| Z464 | CN Sundance Spur bridge | none |
| Z465 | Highway 759 over CN, Seba Beach | 76128-1 |
| Z466 | CN over the Sturgeon River, Villeneuve | 79008-1 |
| Z467 | CN bridge in St. Albert | none |
| Z468 | Baseline Road over CPKC | 77289-1 |

- **Z453 (Weed Creek) is not modelled:** the satellite view shows the middle of the bridge gone.
- **Mostly assumed:** Z449 to Z452, Z454, Z455, Z460 to Z462, Z464 and Z467 have no record and no ground photograph. The type and spacing of their supports are assumed.
- **Z448, Z454, Z455, Z460 and Z464 stand on the sim's own ground** (`gen_bridges.ON_GROUND`; no LiDAR). Check their far ends first.
- **Z454 and Z455 are disused:** bare timber decks with no rails.
- **Z463:** the LiDAR shows no opening at the channel, so the sim ground may bury the span.
- **Lane paint that could flicker, fixed 2026-12-27:** at skewed joints the paint lay in or just under the pavement. `bridgelib.settle_paint`, called by `save_chunks`, now lifts it to 2 cm above. 64 sites regenerated; only paint moved, by 5 cm at most. Paint more than 3 cm under another road stays hidden. **Not compiled yet** (the sim was running): close it and run `build.bat bridges`.
- **New shared code:** `tools/railspan.py` (open-deck girder spans, and railway bridges without LiDAR).
- **Compiled 2026-12-27** with the sim closed: `bridges` and `scenery-edmonton-bridges-poi`, both without errors, all 449 placed models in `modelLib.BGL`.
- The next free number is 780.

## 2026-12-28 railway bridges north, northwest and northeast of Edmonton

The CN and CPKC lines on that side were checked against OpenStreetMap, the Alberta bridge export and `placements.json`. William approved 39 bridges, 469 to 507, built in four groups. Z469 to Z482 are in the package compiled 2026-12-28 00:38. **Z483 to Z507 are not compiled yet** (the sim was running): close it, then run `build.bat bridges` and `build.bat scenery-edmonton-bridges-poi`. None has been seen in the sim, and Z483 to Z507 are not in `IN-SIM-REVIEW.md` yet.

| Code | Structure | Alberta |
| --- | --- | --- |
| Z469 | CN over Township Road 542A | none |
| Z470 | CN trestle west of Crozier Avenue | none |
| Z471 | CN over Crozier Avenue | none |
| Z472 | CN over the Sturgeon River, Trestle Ridge | none |
| Z473 | CPKC over Pointe-aux-Pins Creek | none |
| Z474 | CPKC over Ross Creek | none |
| Z475 | CN industrial spur bridge, Fort Saskatchewan | none |
| Z476 | CN over the Sturgeon River, Gibbons | none |
| Z477 | CN over Township Road 564 | none |
| Z478 | CN over the Redwater River, south | none |
| Z479 | CN over the Redwater River, north | none |
| Z480 | CN Athabasca Spur bridge | none |
| Z481 | CN bridge near Bruderheim, east | none |
| Z482 | CN bridge near Bruderheim, west | none |
| Z483 | Highway 43 over CN, Onoway | 77303-1, 77303-2 |
| Z484 | CN bridge east of Onoway, west | none |
| Z485 | CN over Kilini Creek | none |
| Z486 | CN over the Sturgeon River, Gunn | none |
| Z487 | CN bridge east of Onoway, east | none |
| Z488 | CN bridge west of Onoway | none |
| Z489 | CN bridge beside Highway 43, Cherhill | none |
| Z490 | CN over the Pembina River, Sangudo | none |
| Z491 | CN trestle west of Sangudo 1 | none |
| Z492 | CN trestle west of Sangudo 2 | none |
| Z493 | CN bridge west of Sangudo 3 | none |
| Z494 | CN bridge west of Sangudo 4 | none |
| Z495 | CN bridge west of Sangudo 5 | none |
| Z496 | Rochfort Bridge | 74270-1 |
| Z497 | CN trestle east of Mayerthorpe | none |
| Z498 | CN over Range Road 83, Mayerthorpe | none |
| Z499 | CN over the Little Paddle River, Mayerthorpe | none |
| Z500 | CN bridge northwest of Mayerthorpe | none |
| Z501 | CN trestle over Highway 16, Magnolia | 74420-1 |
| Z502 | CN bridge east of Entwistle | none |
| Z503 | CN over the Pembina River, Entwistle | 02031-1 |
| Z504 | CN bridge at Lakeshore Road | none |
| Z505 | CN bridge west of Wildwood | none |
| Z506 | Highway 16A over CN, Entwistle | 71352-1 |
| Z507 | Range Road 75A over CN, Evansburg | 75994-1 |

- **Z471 is an arch under the fill,** not a deck: Street View shows a concrete arch with stepped block walls over Crozier Avenue.
- **No ground photograph** of Z470, Z472 to Z474, Z476 and Z478 to Z480: their type comes from the satellite view and the LiDAR, their member sizes are assumed.
- **New shared code:** `railspan.mixed` (trestle with girder spans), and `open`, `caps` and `deep` in `trestle.timber_deck`.
- **Low-detail versions:** `bridgelib.auto_lods` skipped models of 1,000 to 1,583 vertices, so they had no version under 1,000. Fixed; R284, Z421, Z440, Z444 and Z445 regenerated. The buildings B264, B265, B269, B276 to B278 and B280 write their own versions and still break the rule.
- **Tracks moved sideways:** west of Onoway the OSM line runs 1 to 3 m beside the real track. The bridges stand on the line the LiDAR shows, so check them against the track the sim draws.
- **Z484 is shorter than OSM says:** its west half is on fill. Only the east 31 m is open.
- **Z499 (Mayerthorpe) is the 2016 replacement:** the LiDAR is older than the fire of 26 April 2016, so the new fill and the steel bridge come from the satellite view. The fill is part of the model, because the sim ground may still be the valley floor.
- **Z496 (Rochfort Bridge) is the longest model here:** 798 m in three parts, 125,000 vertices at full detail. The Alberta record says 849 m; OSM and the LiDAR show 798.
- **Mostly assumed:** Z490 to Z495, Z497, Z498 and Z500 have no ground photograph. Their type comes from the satellite view, their member sizes are assumed.
- **New shared code:** steel towers, deck trusses and earth fill in `railspan.mixed`; a chain `off` that changes along the line in `interchange.py`.
- **Z501 (Magnolia):** the three spans by Highway 16 follow the Alberta record. The number and spacing of the steel towers are read roughly off the photographs. At the west end the ground is already up at the girders, so the last support is a low concrete seat, which is assumed.
- **Z503 (Entwistle):** the four towers come from bearings in one Street View picture. The end spans are assumed. The twin Highway 16 bridges beside it are not modelled.
- **Z502, Z504 and Z505** have little or no photograph from the ground; their members are assumed.

## What this is

Version 0.2.0 holds the Tier 1 downtown valley: 15 models and 16 placements (R306, R305, R307, R311, R309, R308, R310, P152, B254, B255, F256, V257, N258, N259, N260). Flat-colour glTF built by `scenery-edmonton-bridges/tools/gen_bridges.py` from the reference data; what is sourced and what is assumed is in `docs/edmonton-bridges/MODEL-NOTES.md`. Compiled, not yet seen in the sim. `PackageOrderHint` is `CUSTOM_WORLD_SCENERY` because these are city objects, not an airport.

## Build

From the repo root: `build.bat bridges` (PowerShell: `cmd /c ".\build.bat bridges"`). Short name `bridges` matches the folder `scenery-edmonton-bridges`. See `CLAUDE.md` for the SDK path override.

Built on 2026-10-14 with the sim closed (the 0.1.0 text follows; 0.2.0 compiled the same way, with a `ModelLib` asset group added). `_PackageInt/_RPTErrors.xml` is empty and `Packages/cardboardgt-scenery-edmonton-bridges/Scenery/cardboardgt/edmonton-bridges/edmonton-bridges.bgl` was written (56 bytes, nothing placed). `fspackagetool` did not write `layout.json`; one was added from the built files so the package folder has an index. Both `Packages/` and `_PackageInt/` are gitignored.

## What to model

Three inventories. `docs/edmonton-bridges/bridges.md` is the North Saskatchewan crossings from Devon to Scotford. `docs/edmonton-bridges/freeway-bridges.md` is the freeway structures on VFR lines among CYXD, CYED, CYEG, CZVL, CFB6, and CEZ3. `docs/edmonton-bridges/lrt.md` is the above-ground LRT stations, viaducts, and extension bridges. The freeway list names the cross road on the QE2, Yellowhead, Henday, Whitemud, and Sherwood Park Freeway decks, and records the Henday, Whitemud, Terwillegar, Groat, and Capilano bridges left off. Highway 16 west of the Henday, Highway 21, and the other crossings added on 14 October are plotted as crosses and still left off the include list. Deck, approach, ramp, and cross-road geometry for every plotted road and river bridge is in `bridge-geometry.json`. Above-ground LRT centreline geometry, including construction and unfunded alignments, is in `lrt-tracks.json`. The build order is `docs/edmonton-bridges/PRIORITY.md`. It ranks every included and excluded bridge, viaduct, and station by how it reads from the air, whether it falls on a VFR approach, and whether it is a named fix on the Edmonton VFR terminal chart or the City Centre helicopter chart. First box is the High Level Bridge and the Dudley B. Menzies Bridge together. Reference briefs for R304–R311, the Groat ravine decks G116, G117, Z125, T133, and G119, P152 and B254, N258, N259, N260, F256, and V257 are in `docs/edmonton-bridges/reference/`. Numbers are unique across every prefix. Yellowhead is 58–87, the North Saskatchewan is 284–332 and Whitemud is 333–343 (see `RENUMBERING.md`); the other bridges are 27–57, 92–136 and 281–283. Stops are P137–P189, at-grade track is K190–K253, and the later codes are listed in `lrt.md` and `bridges.md`. The prompt for the next reference subagent is `docs/edmonton-bridges/reference-prompt.md`. Fill the braces and send one structure at a time. The named checkpoints Bridges, Quesnell, Bremner Cloverleaf, and Sherwood Park Cloverleaf come next. Do not place anything inside the `CYXD Airport Area` polygon; NAIT and Blatchford Gate are inside it.

## 2026-12-27 Buildings and the upper river bridges

- **Generated and checked 2026-12-27, not compiled yet:** the sim was running. Close it, then run `build.bat bridges` and `build.bat scenery-edmonton-bridges-poi`.
- **Buildings:** B271 Rossdale plant, B263 ambulance station, B264 TELUS building and mast, B265 library and health centre, B268 McNally, B269 Pastoral Centre, B277 to B280 churches. Shared code: `tools/lowrise.py`.
- **Houses on 85 Street:** B266 (before 2026-12-28: B413 to B415), both sides, 92 to 98 Avenue, with their garages (`tools/houses85.py`). The east side from 90 to 95 Avenue is left out: the Holyrood Gardens townhouses there were boarded up in July 2025, and the other buildings are apartments. Empty lots in June 2025: 9551, 9571/9573 and 9635.
- **Upper river:** R284, R286 and the R288 intake walkway. They have no LiDAR, so `gen_bridges.ON_GROUND` sets them on the sim's own ground at one end.
- **On hold:** B272 to B274 (downtown), until William has looked for them in the sim.
- **B264 confirmed:** 8807 85 Street NW has a TELUS board on its west wall (Street View, July 2025).
- **Walls:** B264, B265, B269, B277, B278 and B280 were redone from Street View. Sides that no street shows are assumed.
- **B277 bell tower:** not in the 2018 LiDAR. Place and height (25.8 m) are worked out from two Street View pictures, to about 1 m.
- **Check in the sim first:** how R284, R286 and R288 sit on the ground (the far end can float or sink), and whether the sim's own buildings are gone under the new ones.
- Sources and guesses: the top of each `tools/site_*.py`, and `reference/BUILDINGS.md`.

## 2026-12-27 LRT yards and the 111 Street bridge at Blackmud Creek

- **Generated and checked 2026-12-27, not compiled yet:** the sim was running. Close it and run `build.bat bridges`. The last compiled package has everything up to Capital Line South.
- **POI markers:** generated for every modelled code (367), not compiled. The Valley Line West stop centres in `draw-map.py` were up to 555 m off and now match `PRIORITY.md`. Run `build.bat scenery-edmonton-bridges-poi` too.
- **New codes:** Z408 (111 Street over Blackmud Creek), B409 D.L. MacDonald Yard, B410 Gerry Wright, B411 Lewis Farms, B412 Llew Lawrence. The next free number is 413.
- **Yards:** `tools/lrtyards.py`, from `lrt-yards.json`. Tracks, halls with a door at each track, aprons, wires and poles. Sources and guesses: `reference/LRT-YARDS.md`.
- **B409 and B410:** tracks and outlines from OSM, roof levels from the 2018 LiDAR.
- **B411 and B412:** under construction, modelled finished. Their heights and colours are assumed. B412 is traced from the City's preliminary plan, to about 4 m.
- **Z408:** two decks, 11.6 and 15 m wide, with the path on the west one. Levels and edges from the LiDAR, deck ends from the 2019 aerial. The three spans, girders and piers are assumed. OSM draws the southbound road about 7 m too far east at the creek, so the sim's own road may not line up with the west deck.
- **Terrain:** cut under the gravel at B411 (25 polygons, a 10 m stockpile stood there in 2018) and B412 (77).
- **Check in the sim first:** the terrain cuts at B411 and B412, how the yard tracks join the main line, and the road ends at Z408.
- **Not built:** fences, parked trains, the storm pond at B412, car parks at B409 and B410, and the Gerry Wright expansion mapped to open in 2028.

## 2026-12-27 Capital Line South, phase 1

- **Compiled 2026-12-27, not seen in the sim.** `build.bat bridges` gave no errors.
- **Built, as if finished:** 3.3 km of double gravel track outside the bridges and the underpass, from Century Park to Heritage Valley North (K201 extended, K202 to K204); the Blackmud Creek bridge (T134); the 23 Avenue underpass (U407); and the Twin Brooks (P177) and Heritage Valley North (P178) stations.
- **Main source:** the City's 2024 booklet (preliminary design from 2020, "subject to detailed design"): portal positions, platforms, the look of both stations. Read, not stored.
- **Twin Brooks moved:** our estimate was north of the creek. The station is just north of 9 Avenue.
- **Two tracks from one mapped line:** `SPREAD` in `lrtlib.py` spreads them for the platforms, and moves them 3 m west at T134 to stay 5 m clear of the road bridge.
- **T134:** the deck follows the road bridge's 2018 LiDAR level. Three equal spans of four girders are assumed from the published count of 12.
- **U407:** rail depth is assumed, 6.5 m below the street at the portals. The City removes most of the berm beside the south ramp, so the terrain is levelled there.
- **Check in the sim first:** the U407 ramps and the levelled berm, the fill at both ends of T134, and old road surface showing across the north ramp (111 Street is being moved there).
- **Not built:** the shared-use path away from T134, and phase 2.
- **T133:** the Valley Line West track slab was level with the bridge's east approach slab and would have flickered. Fixed.

## 2026-12-27 stations, freeway decks and Valley Line West

- **Compiled 2026-12-27, not seen in the sim.** `build.bat bridges` gave no errors.
- **Northeast stations:** Coliseum (P139, new), Stadium (P140), Belvedere (P138) and Clareview (P137) have their own designs, in `tools/lrtstations.py`. Sources and guesses: `reference/LRT-STATIONS.md`. The other stops keep plain canopies.
- **Freeway decks:** 47 decks at H39, H52, H53, H54, R319 and Y82 to Y86 were measured on the 2018 LiDAR. 34 were off-centre by up to 4.5 m or 1 to 10 m too narrow, because they had been centred on the OSM line. Their edges now come from the LiDAR (`t`), within 0.3 m for the single decks. Carriageways that share one structure (Y83, Y84, Y85) no longer have a gap between them.
- **Valley Line West:** 11.5 km of double track (K223 to K239) and 14 placeholder stops. It meets the bridges H37, T131 and T133 and the 102 Street track. Near H37 the track bends 2.2 m south to meet that model's rails.
- **Stop positions corrected:** the platforms mapped at 112 Street, 107 Street and 106 Street are MacEwan Arts, NorQuest and Alex Decoteau. `lrt.md` had the stops from 124 Street eastward too far east.
- **Assumed:** P161, P162 and P170 to P173 stand beside the cross street in their name. Lewis Farms should have a centre platform, but the mapped tracks are too close together for one, so it has side platforms.
- **Ground:** the LiDAR is from 2018, before construction, so the track follows the old street level.
- **Not built, by decision (William):** P147 NAIT and P148 Blatchford Gate.

## 2026-12-27 LRT track, portals and stops modelled

- **Compiled 2026-12-27, not seen in the sim.** `build.bat bridges` gave no errors; it includes the grey railings.
- **Ten portals and underpasses** (new codes U397 to U406), including the Chinatown gate (U397). Sources: `reference/LRT-PORTALS.md`.
- **All in-service ground-level track**, 26.9 km of double track, and 19 stops. Builder: `tools/lrtlib.py`; data: `lrt-ground.json`.
- **Track type (William):** the Valley Line is flat concrete, the Capital and Metro Lines gravel. K209, the P152 stop and the R310 ramp were changed from ballast to match.
- **Rail level:** 0.40 m above the 2018 ground on ballast, 0.17 m on the slab, 0.10 m at crossings. Connors Hill (K209) is levelled to a steady 5.3 % because the survey is older than the line.
- **Assumed:** the stop canopies are plain and alike; catenary poles are about every 42 m.
- **C123:** its grass slopes covered the LRT tracks. Fixed with `KEEP_CLEAR`.
- **Check in the sim first:** the ground inside the trenches (U397, U402, U405), and whether track shows above the ground everywhere.
- **Not built:** P147 and P148 (inside the CYXD airport polygon), and everything under construction.

## 2026-12-27 the rest of the bridge list modelled

- **Compiled 2026-12-27, not seen in the sim.** Both packages built in the worktree with no errors (214 models). Build them again in the main checkout, because `Packages/` is not committed.
- **67 more sites**, one commit each: the south and east Henday, QE2, river footbridges, Yellowhead west, the north-side highways, CN and LRT bridges, St. Albert footbridges, and eight far river and highway bridges. Q396 is a new code. The least certain ones are listed in `MODEL-NOTES.md`.
- **Q96 rebuilt:** it does have LiDAR. The first version was 1.6 m too low.
- **Approach humps:** 34 bridges built on 2026-12-26 had humps of 1 to 3 m from vehicles in the LiDAR. Fixed with `NEAR_FIT`.
- **Railing colour:** the shared default is now galvanized grey (William's decision), and the older sites were rebuilt with it. Only the colour changed. Blue stays where a photograph shows it: C122, R305, R316 and R317. Compiled 2026-12-27.
- **Lateral position:** two ways of reading the LiDAR differ by 1.25 m; see `DATA-SOURCES.md`. M352, Q353, D354 and Z377 may be about 1 m to one side.
- **Not built:** Y72 (on hold, William), Y74, T134 and R320 (too new for the LiDAR); Q98 (nothing to see); Z375 and Z376 (under trees); R290 and R292 (no spans published); R287, R289, R294 to R296 and R325 to R328 (no 1 m LiDAR); R284 to R286 and R288 (reviewed 2026-12-27: they can be built on the sim's own terrain; see `PRIORITY.md`).

## 2026-12-26 Cement Plant, Whitemud Drive, R298/R299, H36, Q96 and R297 modelled

- **Not compiled:** the sim was running. Close it and run `.\build.bat bridges`, then `.\build.bat scenery-edmonton-bridges-poi`. Nothing here has been seen in the sim.
- **B378 Cement Plant** (`site_b378.py`), the VFR checkpoint VCCMT. New code.
- **R298 and R299** (one model, with the path under the eastbound bridge), **H36** (with the ramp bridge at 87 Avenue), **Q96** and **R297 Devon Bridge**.
- **Whitemud Drive:** every in-service bridge that carries traffic, people or trains over it, from 184 Street to 34 Street. W333 to W336, W338 to W342 were on the list. W379 to W395 are new codes: six footbridges, the CPKC railway, and ten road crossings. T128 is in W341's model and T129 in W388's.
- **Q96** was built from a 30 m model here, and rebuilt on LiDAR the next night.
- **Tools:** `tools/footbridge.py` (footbridges) and `docs/edmonton-bridges/fetch-aimed-photos.py` (Mapillary frames that face the structure).

## 2026-12-25 H348, Q349 and H350 added to the inventory and built

- **H348 Henday / 170 Street** (`site_h348.py`, Alberta 85087-1): one steel structure with a path.
- **H350 Henday / 82 Street** (`site_h350.py`, Alberta 85094-1): found while checking the Alberta list for gaps. With H348 and H350, every in-service road bridge that the list has on Highway 216 between H39 and Manning Drive is modelled.
- **Q349 Highway 2 / CN, Morinville** (`site_q349.py`, Alberta 76054-2 and -3). The northbound bridge was replaced in 2024. No source shows it finished, so its level and width are inferred.
- `PRIORITY.md`, `freeway-bridges.md`, the map and the POI markers carry all three. The package builds (exit 0). Not seen in the sim.
- 347 is skipped: it is G347 (Groat Road).
- **27 more north-side bridges are in the inventory, not modelled:** codes 351 to 377, from the Alberta list. They are on Highways 15, 21, 28A, 37, 643 and 825, in St. Albert, and in north Edmonton (mostly CN). See "North side, from the Alberta list" in `PRIORITY.md`. Not scored yet.

## 2026-12-25 the Groat Road complex built

Every bridge on Groat Road from Hawrelak Park to 107 Avenue is now modelled, with Wellington Bridge beside it. The package builds (exit 0). Not seen in the sim. Details are in each folder's `HANDOFF-T2.md`.

| Code | Bridge | Alberta |
| --- | --- | --- |
| R304 | Groat Bridge over the river | 74030-1 |
| G347 (new) | Groat Road over Victoria Park Road | 74281-1 |
| G116 | Emily Murphy Park Road (Mayfair Bridge) | 76535-1 |
| G117 | 102 Avenue | 02111-2 |
| Z125 | Wellington Bridge, the new clear span | not in the export |
| T133 | Stony Plain Road with the Valley Line | not in the export |
| G119 | 107 Avenue (Glenora Overpass) | 76536-1 |

- **Z125 is mostly assumed.** The bridge is due at the end of 2026, and no drawing or photograph of it was found.
- **G347 was missing from the inventory.** It is in the same rehabilitation contract as Groat Bridge.
- **R304's length was corrected** to 289.5 m between the joints.
- **Shared code:** `tools/groat.py` is new. `terrain.FLATTEN_ONLY` is now empty, because R304 has a model.
- **Not updated:** `draw-map.py`, the regional map and the POI markers. G347 has none.

## 2026-12-24 W343, Y87 and D115 built

Three east-side sites, each a configuration for `tools/interchange.py`. The package builds (exit 0) with all three. Not seen in the sim. Sim checks are in each site's `HANDOFF-T2.md`.

- **W343 Whitemud / 17 Street** (`tools/site_w343.py`): Whitemud Drive over 17 Street, and Whitemud Drive with two ramps over CN.
- **Y87 Highway 16 / Highway 824** (`tools/site_y87.py`): three spans on leaning pier legs in the median.
- **D115 Highway 28 / Highway 28A** (`tools/site_d115.py`): four skewed spans. Its levels come from NRCan's 1 m mosaic, because the 2018 flight does not reach Gibbons.

## 2026-12-24 Sherwood Park Freeway built

Every bridge along the freeway from Mill Creek to the Henday is now modelled (H52 was done before). The package builds (exit 0) and the BGL holds all seven models. Not seen in the sim. Details are in each folder's `HANDOFF-T2.md`.

| Code | Bridge | Alberta |
| --- | --- | --- |
| S104 | Mill Creek Bridge, 82 Avenue | 06617-1 |
| S106 | Eastbound freeway over Argyll Road | 76097-2 |
| S344 (new) | CPKC tracks over the freeway | 76096-1 |
| S105 | 50 Street over the freeway | 76095-1 |
| Z126 | 50 Street over the CPKC tracks and 82 Avenue | not in the export |
| S345 (new) | 34 Street over the freeway, and the freeway over CN | 76094-1, 76093-1 and -2 |
| S107 | 17 Street over the freeway | 76092-2 and -4 |

- **Z126 is the least certain.** It opened in 2024 and 2025, after the LiDAR and the aerial, so its levels are designed from the rail clearance.
- **S106 was split.** Its marker stood halfway between two places. It is now the Argyll Road flyover; the eastern part is S345.
- **Not updated:** `draw-map.py`, the regional map and the POI markers. S106's marker is still at the old halfway point, and S344 and S345 have none.
- **Shared code,** all opt-in: deck keys `sidewalk`, `sidewalk_w`, `t_c`, `rail_sw`, `piers` and `leg_t`, and the chain key `side_sw` for retaining walls. The 76 other sites give the same meshes as before.

## 2026-12-24 R322 built

R322, the CN bridge west of Scotford, is modelled by `tools/site_r322.py`: six weathering-steel plate-girder spans of 46.8 m on five concrete piers, with a ballasted deck, walkways and railings. It is the bridge on CN's relocated line (late 1980s), not the 1905 truss. No drawings were found. The plan and levels come from OSM, the 2018 LiDAR and Esri imagery; girder depth and pier sizes are scaled from two photographs. The package builds (exit 0). Not seen in the sim. Details: `reference/R322-cn-scotford/HANDOFF-T2.md`.
## 2026-12-24 north Henday and beyond: H40 to H46, D114, Q102, Q346, Q103

Eleven sites, 16 Alberta structures. The package builds (exit 0). Not seen in the sim.

| Site | Module | Alberta |
| --- | --- | --- |
| H40 | `site_h40.py` | 85084-1 |
| H41 | `site_h41.py` | 85085-1, -2; 85086-1, -2 |
| H42 | `site_h42.py` | 85088-1 |
| H43 | `site_h43.py` | 85089-1; 85090-1, -2 |
| H44 | `site_h44.py` | 85091-1 |
| H45 | `site_h45.py` | 85093-1, -2 |
| D114 | `site_d114.py` | 85103-1 |
| H46 | `site_h46.py` | 85095-1 |
| Q102 | `site_q102.py` | 79464-1 |
| Q346 | `site_q346.py` | 876-1 |
| Q103 | `site_q103.py` | 76102-1, -2 |

- **Q102 was in the wrong place.** The inventory point was the Highway 37 bridge over the Sturgeon River. That bridge is now Q346, and Q102 is at the Highway 2 interchange, 53.7162, -113.6400. The map script, the POI marker and `bridge-geometry.json` are corrected. `bridge-geometry.json` has no Q102 entry now; use the one in its reference folder.
- **Found, in no inventory:** the Henday bridge at 170 Street and the Highway 2 pair over CN at Morinville. Modelled the next day as H348 and Q349.

## 2026-12-24 the east Henday finished: H281, H51, H49, H48, H47

Every in-service Alberta road bridge on Highway 216 from Highway 14 to Manning Drive is now modelled. This run added 21 structures (27 decks) in six models. The package builds (exit 0). Not seen in the sim.

| Site | Module | Alberta |
| --- | --- | --- |
| H281 34 Avenue | `site_h281.py` | 85072-1 |
| H51 Baseline Road | `site_h51.py` | 77556-5, -6, -7 |
| H49 Aurum Road | `site_h49.py` | 85102-1 |
| H48 153 Avenue | `site_h48.py` | 85101-1 |
| H47 over 18 Street (Victoria Trail) and the CN lines | `site_h47e.py` | 85099-1, -2; 85100-1, -2; 85098-1 to -4 |
| H47 Manning Drive | `site_h47.py` | 85097-1 to -7 |

- **New shared options, all opt-in.** `bare` on a deck: sides that join another deck of the same structure get no parapet, and the fascia no longer shares a plane with the deck top. `KEEP_CLEAR` on a site: grass slopes stop at the lower roads and tracks beside them. A deck whose OSM way has no `layer` tag counts as layer 1. `tools/deck_marks.py` draws lane lines, medians, barriers, gore bars and lamps from a site's `MARKS`.
- The 46 older models that use the shared code were rebuilt in memory and are identical to master's.
- **Slopes over lower roads, fixed (2026-12-24).** Without `KEEP_CLEAR`, 4:1 slopes ran out over ramps, side roads and track where the real bridges have retaining walls. Buried lengths found, and now cleared: H39 201 m, H50 about 540 m, Y83 210 m, H47 195 m. H39 has its own builder and uses the same code (`low_points`, `low_gaps` in `interchange.py`). At H50, 12 m remain where one ramp section fades out under the next; that is intended. The other older sites were not checked for this.
- **Deck edges no longer z-fight (2026-12-24).** The fascia top lay in the plane of the deck top on every `girder_deck` bridge (H50 444 m2, H39 297 m2, H38 68 m2). It is now 2 cm lower. All 73 sites were scanned: only Y81 has any left (2 m2). Where two drawn roads merge, their asphalt still overlaps at one level (same colour).
- Still open on the ring: the south (H55, H283, H56, H57), and the north and west diamonds. W343 Whitemud / 17 Street is not on the Henday and is not modelled.

## 2026-12-23 H38 and H282 built, H50 corrected, bridges-refs merged

The `bridges-refs` branch (2026-11-09) held references and early models for H38 and H50, in the old codes. Its references are merged; its models are not used.

- **H38 Henday / Stony Plain Road** is new: `tools/site_h38.py`, six decks. The package builds (exit 0). Not seen in the sim.
- **H50** keeps its model, with deck edges corrected from the LiDAR and the branch's OSM outlines. Most decks were 1 to 4.5 m off to one side and 1.1 m too narrow. N-3 and 78972 S-2 are now one deck each.
- **H282 Henday / Petroleum Way** is new: `tools/site_h282.py`, three decks. Its roads run north to where H50's end, so the two models join (levels within 0.1 m). Builds (exit 0). Not seen in the sim.
- `interchange.py` has a new site option, `APPROACH_HOLD`. Eight other sites were rebuilt with it and are unchanged.
- **Done 2026-12-27:** the other sites built before `t` came into use (H39, H52, H53, H54, R319, Y82 to Y86) were measured and corrected; see the top entry.

## 2026-12-23 renumbering, skewed decks, approach steps

Both packages were rebuilt (exit 0) and hold everything below. Not seen in the sim.

**Codes.** Seven new Yellowhead bridges shared numbers with Whitemud bridges. Yellowhead is now Y58 to Y87, the river R284 to R332 and Whitemud W333 to W343. The old-to-new table is `RENUMBERING.md`. Folders, site modules, model names and POI markers follow.

**Skews.** The older sites were checked against Alberta's skew field, the roads underneath and the joints on the 2019 aerial. These decks are no longer drawn square:

| Site | Decks | Skew |
| --- | --- | --- |
| C120, C121, C122, C123 | all | 21, 17, 17, 46 to 50 degrees |
| H39 | WS1, EN1, EN3 | 54, 44, 20 |
| H50 | NW3, ES9, N650, S650, NW650, S78 | 61, 35, 35, 35, 42, 5 |
| H52 | E7, W8, EN2 | 16, 16, 26 |
| H54 | N1, S1 | 53, 55 (Alberta 40, Gauer 53) |
| R319 | both decks | 13 |
| Y82 | B142, B133, CN73798 | 23, 39, 29 |
| Y83 | E, W, SE, ER1, WR | 52, 52, 45, 39, 60 |

C121 has no published skew; its joints are skewed on the aerial. H39 WS1 is published as 45, but the aerial shows about 54. Left square: decks with no published skew and no skewed joint seen (H54 E1, W1 and W2, Y83 ER2, Y82 CN76655 and CN82181, the long H50 flyovers), and R302 Quesnell (7 degrees), H27's railway deck 85022-2 (12 degrees) and Y86 (2 degrees), which have a small skew their own builders do not draw.

**Approach steps.** Y79's and Y81's chains have an `app` length now. Every joint on the 23 sites checked is within 0.02 m of its deck; before, Y79 had 1.5 m steps and Y81 0.5 m.

**LODs.** All 76 models end in an LOD under 1,000 vertices, counted from the glTF files. B276 has 2,160 vertices and a 950-vertex last LOD. An earlier note here gave it 3,800, which was wrong.

## 2026-12-22 Y66 and Y80 modelled

184 Street over the CN tracks (Alberta 85131-1, `tools/site_y66.py`) and the CN bridge over 50 Street (Alberta 82248-1, `tools/site_y80.py`), both on `interchange.py`. Details: `reference/Y66-184-street-cn/HANDOFF-T2.md` and `reference/Y80-cn-50-street/HANDOFF-T2.md`. Compiled; the 2026-12-22 run had written the BGLs although it reported NO BUILD.

Wayne Gretzky Drive over the CN and LRT tracks (81772-1 and -2) was listed as not modelled. It is C123 Grant Moellmann, built 2026-12-14.

New `interchange.py` options: `app` and `slope` on a chain, track offsets in `rail`, `shafts` and `level_of` on a deck. The other 34 sites that use the shared code give the same meshes as before.

## 2026-12-21 Y79 built

50 Street over Yellowhead Trail, the L. Leclerc Bridge (Alberta 82247-1), `tools/site_y79.py`, on the shared `interchange.py`. A new site setting, `APRON`, ignores LiDAR samples close to the deck ends, where signal masts and the cut for the road below bend the approach profile. Details: `reference/Y79-yellowhead-50-street/HANDOFF-T2.md`.

## 2026-12-21 Y81 built

Victoria Trail over Yellowhead Trail (Alberta 78520-1), `tools/site_y81.py`, on the shared `interchange.py`. The deck widens to the south for a ramp, so decks have a new option, `t1`: the lateral extent at the far end, with the deck splaying evenly from `t`. Details: `reference/Y81-yellowhead-victoria-trail/HANDOFF-T2.md`.

## 2026-12-21 Y69 built

The CN Silton Industrial Lead over Yellowhead Trail (Alberta 79067-1), `tools/site_y69.py`, on the shared `interchange.py`. This bridge had no box in `PRIORITY.md`; Y69 is a new code. Details: `reference/Y69-yellowhead-cn-164-street/HANDOFF-T2.md`.

## 2026-12-21 Y73 built

The two CN bridges over Yellowhead Trail at 121 Street (Alberta 79069-1 and -2), `tools/site_y73.py`, on the shared `interchange.py`. Rail decks can now be off-centre from their track (`t`). New code, no box before. Details: `reference/Y73-yellowhead-cn-121-street/HANDOFF-T2.md`.

## 2026-12-21 Y78 built

The CN and LRT corridor over Yellowhead Trail at Santa Rosa (Alberta 77979-1), `tools/site_y78.py`, a skewed slab with its retaining walls. New code, no box before. Details: `reference/Y78-yellowhead-santa-rosa/HANDOFF-T2.md`.

## 2026-12-21 Skewed decks in `interchange.py`

A deck can now have a `skew`: `"road"` makes the joints, piers and cross-frames parallel to the road or track below, and a number gives metres along per metre to the left. The approach road's end turns to meet it. A `twin` deck takes the skew and joint lines of the deck it names. Y67, Y68, Y70 and Y71 use it, checked against the joints on the 2019 aerial. Y65's joints are square. The older sites were reviewed on 2026-12-23, see above.

The site switch `APPROACH_T` slides the approach roads over to meet decks that are off-centre on their OSM line (`t`). L113, Y65, Y67, Y68, Y70 and Y71 use it. Before, an approach was centred on the line, so its edge missed the deck edge by up to 7.5 m (Y67 westbound), 3.9 m (Y71 southbound) and 3.8 m (L113).

## 2026-12-21 Y77 built

The Wayne Gretzky Drive single-point interchange (Alberta 82246-1), the third trench slab, `tools/site_y77.py` on `tools/trench_slab.py`. Nearby: Santa Rosa over Yellowhead (77979-1) is Y78, and Wayne Gretzky Drive over the CN and LRT tracks (81772-1 and -2) is C123. Details: `reference/Y77-yellowhead-wayne-gretzky-drive/HANDOFF-T2.md`.

## 2026-12-21 Y76 built

The 82 Street single-point interchange (Alberta structure 41170), the same type as Y75: one slab with curved edges over the walled Yellowhead trench, `tools/site_y76.py`. Both sites are configurations for the new `tools/trench_slab.py`. Details: `reference/Y76-yellowhead-82-street/HANDOFF-T2.md`.

## 2026-12-21 Y75 built

The 97 Street single-point interchange (Alberta 79365-1): one 27.9 m slab with curved edges over the walled Yellowhead trench, `tools/site_y75.py`. It only looks right if the sim's terrain has the trench; check that first. Details: `reference/Y75-yellowhead-97-street/HANDOFF-T2.md`.

## 2026-12-21 Y65 built

184 Street over Yellowhead Trail (Alberta 85130-1), `tools/site_y65.py`. The CN overpass at 118 Avenue (85131-1), 230 m south, is Y66. Details: `reference/Y65-yellowhead-184-street/HANDOFF-T2.md`.

## 2026-12-21 Y67 built

Yellowhead Trail over the CN tracks near 178 Street (Alberta 78728-1 and -2), `tools/site_y67.py`. The ends and piers have the published 60 degree skew. Details: `reference/Y67-yellowhead-178-street/HANDOFF-T2.md`.

## 2026-12-21 Y68 built

170 Street over Yellowhead Trail (Alberta 79483-1) and the two five-span bridges over the CN tracks (78239-1 and -2), `tools/site_y68.py`. Details: `reference/Y68-yellowhead-170-street/HANDOFF-T2.md`.

## 2026-12-21 Y70 built

156 Street over Yellowhead Trail (Alberta 85162-1) and over the CN tracks 170 m north (85163-1), `tools/site_y70.py`. Details: `reference/Y70-yellowhead-156-street/HANDOFF-T2.md`.

## 2026-12-21 Y71 built

St. Albert Trail over Yellowhead Trail (Alberta 79068-1) and the path bridge beside it, `tools/site_y71.py`, on the shared `interchange.py`. That module has a new deck option, `cap_mid`, which centres the pier cap on the columns when a deck is off-centre on its OSM line. No other site needs it: L113 has off-centre column stations, but it is drawn with a solid wall pier centred on each half. Details: `reference/Y71-yellowhead-st-albert-trail/HANDOFF-T2.md`.

## 2026-12-21 H37 and T132 built

87 Avenue over the Henday (Alberta 85007-1) and the LRT bridge beside it are one model, `tools/site_h37.py`, with skewed ends. The road deck is within 0.07 m (median) of the 2018 LiDAR. T132's level, girders and width are estimated from the project agreement's rules. The package builds (exit 0). Not seen in the sim. This finishes the T131 box. Details: `reference/H37-henday-87-avenue/HANDOFF-T2.md`.

## 2026-12-21 T131 built, with P163 and P164

The 87 Avenue guideway is modelled as finished by `tools/site_t131.py`: 1,993 m of box girder on 45 Y piers, with the West Edmonton Mall and Misericordia stations. The plan is OSM's; the ground is the 2018 LiDAR. Levels, girder size and pier stations are estimated from the 5.5 m clearance rule, published spans and photographs. Piers were moved off the streets and mall entrances with the 2019 aerial. The package builds (exit 0). Not seen in the sim. Details: `reference/T131-87-avenue/HANDOFF-T2.md`.

## 2026-12-21 T135 built

T135, the Capital Line South bridge over the Henday, is modelled as finished by `tools/site_t135.py`: two 72 m white network arches, a girder span at each end, and the track embankments. edmonton.ca answers again, so the design-build agreement (form, skew, pier types, 6.2 m clearance) and the spring 2026 rendering could be read. The agreement's drawings are not in the published PDF. Span lengths, arch rise (15 m) and levels are therefore estimated from the road layout, the rendering and the clearance rule. Least clearance over the roads is 6.4 m. The package builds (exit 0). Not seen in the sim. Details: `reference/T135-heritage-valley/HANDOFF-T2.md`.

## 2026-12-21 R323 built

R323 Vinca Bridge, Highway 38 south-east of Redwater, is modelled by `tools/site_r323.py`: Alberta 74233-1 (1967), five spans of 49.7, 62.5, 62.5, 62.5 and 49.7 m. The form comes from photographs in Alberta's 2020 project slides: two deep sea-green plate girders, flared wall piers and long wingwalls. The girder depth (3.6 m) is scaled from those photographs. Deck tops are within 0.12 m of the 2018 DSM. `AB-Edmonton-1m` reaches down the river to Vinca, so `fetch-site-data.py` covers it; its coordinate filter, and the one in `fetch-street-photos.py`, now accept sites outside 53 to 54 N and 113 to 114 W. The replacement bridge is in design and not on Alberta's construction program. The package builds (exit 0). Not seen in the sim. Details: `reference/R323-vinca/HANDOFF-T2.md`.

William's instructions for this run (2026-12-21): R323 first, then the empty boxes of `PRIORITY.md` from the top, sections 2 to 8. Structures still under construction are modelled as finished, with unpublished dimensions estimated and marked as assumed.

## 2026-12-21 inventories and POI numbering

No model was built or changed in this step. Three commits touched the bridge work:

- **H281 to H283 (`f28af67`).** 34 Avenue, Petroleum Way and 34 Street are now in `freeway-bridges.md`, `PRIORITY.md` (Henday diamonds) and `draw-map.py`, and the regional map was regenerated. They are not modelled. Their Alberta files are listed under "East Henday" above.
- **North Saskatchewan crossings, now R284 to R296 and R323 to R332 (`28a7f22`).** `bridges.md` now lists the full headwaters-to-border river list with a Code column on both tables. Three upper-course track bridges from OSM were added. They were numbered R284 to R309 then; see the 2026-12-23 renumbering. `draw-map.py` has an `ALBERTA_RIVER` list that is not plotted on the regional map.
- **POI markers (`28a7f22`).** `scenery-edmonton-bridges-poi/tools/gen_poi.py` reads `ALBERTA_RIVER`, and the POI XML was regenerated with 242 markers. B275 Sir William Place is dropped as retired, as the sim draws it already. The status of the POI package is in `docs/edmonton-bridges-poi/STATUS.md`.

The river crossings are placed in `PRIORITY.md`: R323 Vinca (Look 1, Where 2) in section 6 with the Where 2 group, and R284 to R296 and R324 to R332 (Where 1, provisional Look scores) in a new subsection at the end of section 6. Only R323 is built.

Not in git: `docs/edmonton-area/_Next.txt`, a wish list for more POI buildings and houses (the Twin Island Air Park houses, South Cooking Lake, Range Road 215, downtown buildings of note, a 1938 hangar copy at Fort Edmonton Park). Some of it exists already, and it needs a check in the sim.

Still open, in the order of `PRIORITY.md`: the sim check (Next, item 1); W343 Whitemud / 17 Street, which is in the H53 box (modelled 2026-12-24); the section 4 Groat cluster (modelled 2026-12-25); the H281 to H283 diamonds and the rest of the Henday diamonds; and the section 8 buildings other than B262 and B276.

## 2026-12-15 H53 built

H53, Whitemud Drive over the Henday at the east city limit, is modelled by `tools/site_h53.py`, a configuration for `tools/interchange.py`. It has the two 1997 decks of Alberta 81157:

- 81157-1, eastbound (south deck), and 81157-2, westbound (north deck).
- Each has four spans of 29, 37, 37 and 29 m (132 m), a 17.6 m gross deck and precast concrete girders (span type CBC).
- Under the decks: the two Henday carriageways and the two collector-distributor roads.

Deck tops are within 0.03 m of the 2018 DSM. The modelled clearances are 5.5 and 5.6 m; Alberta publishes 5.4 and 5.5 m. The brief was written inline from the Alberta export, OSM, the 2018 LiDAR and the 2019 aerial; no photos were gathered. W343, the Whitemud / 17 Street flyover in the same PRIORITY box, is not modelled yet. The package builds (exit 0).

**East Henday, Highway 14 to the river: what is still missing** (Alberta export, read 2026-12-15, in-service bridges on Highway 216): H281 34 Avenue, 85072-1 (2007); H51 Baseline Road, 77556-5, -6 and -7 (2016); H49 Aurum Road (130 Avenue), 85102-1 (2016). Modelled: H54, H53, H52, H282 (2026-12-23), H50, R319. H281, H282 and H283 (34 Street on the south ring, 85069-1, 2007) were in no inventory; they were added on 2026-12-15 to `freeway-bridges.md`, `PRIORITY.md` (Henday diamonds) and the map. Not seen in the sim. Details and assumptions: `reference/H53-henday-whitemud-east/HANDOFF-T2.md`.

## 2026-12-15 M112 built

M112, 99 Avenue over Highway 15 in Fort Saskatchewan, is modelled by `tools/site_m112.py` (an `interchange.py` configuration). It has three decks:

- Alberta 77530-1 (1974), 99 Avenue north-eastbound: one 32 m span.
- Alberta 77530-2 (1997), 99 Avenue south-westbound: one 34 m span.
- Alberta 74540-1 (1957), the old road flyover 180 m north-west, now a trail: three spans, 61 m.

The reference brief was written inline from the Alberta export, OSM and the 2018 LiDAR; no photos were gathered. The package builds (exit 0). Not seen in the sim. Details and assumptions: `reference/M112-highway-15-99-avenue/HANDOFF-T2.md`.

## 2026-12-14 R321 built

R321, the Highway 15 river bridges at Fort Saskatchewan, is modelled by `tools/site_r321.py`. It has three parts, all from Alberta 74452:

- The 1957 bridge: 8 spans, 353.8 m. It is drawn as a deck truss with rolled-beam end spans. The last three span lengths are inferred.
- The 2022 bridge: 5 spans, 337 m, on weathering-steel girders.
- The 2023 path, hung under the 2022 bridge.

The 2018 LiDAR shows only the old deck. The twin is given the old deck's grade. The package builds (exit 0). Not seen in the sim. Details and assumptions: `reference/R321-highway-15-fort-saskatchewan/HANDOFF-T2.md`.

## 2026-12-14 R312 Capilano and C120 to C123 built

R312 Capilano Bridge is modelled by `tools/site_r312.py`: Alberta 76741-1, five spans of 45.7, 61, 76.2, 61 and 45.7 m. One 29.3 m deck carries the west path, six lanes and a median. Red girders sit behind a tall cream fascia, on piers of two tapered shafts (from the 2014 photograph). The four Capilano Drive / Wayne Gretzky Drive decks are configurations for `tools/interchange.py`: C120 106 Avenue (76765-1), C121 Ada Boulevard (76880-1), C122 112 Avenue (02428-1) and C123 Grant Moellmann (81772-1 and -2). C121, the green slant-legged steel frame, uses the new opt-in deck key `legs`. Its chain uses reversed ways (negative ids, also new and opt-in). Other sites are unchanged. The package builds (exit 0). Not seen in the sim. Details: `reference/R312-capilano/HANDOFF-T2.md`.

## 2026-12-14 R319 built

R319, the Henday northeast river bridges, is modelled by `tools/site_r319.py`: Alberta 77081-1 and -2, two decks of four spans each (67, 85, 85 and 67 m) with weathering-steel girders on two-column piers. The 77081-3 path hangs under the southbound deck, between that deck's columns. Deck tops are within 0.12 m of the 2018 DSM. The package builds (exit 0). Not seen in the sim. Details: `reference/R319-henday-northeast-river/HANDOFF-T2.md`.

**Generator note:** the scratchpad venv's Pillow writes `bridge_palette.png` with different bytes. Restore it with `git checkout` after each `gen_bridges.py` run, as before.

## 2026-12-14 L113 built

L113 Highway 14 / Highway 21 is modelled by `tools/site_l113.py`: Alberta 77126-1 (1972), one deck with two 36.6 m FC (precast concrete girder) spans on a solid wall pier in the Highway 14 median. OpenStreetMap draws it as two lines 9.2 m apart. It is drawn as two 11.75 m halves that meet where the 2018 LiDAR puts the deck's centre. The girder depth is set by the measured clearances, and deck tops are within 0.05 m of the 2018 DSM. `interchange.py` gained opt-in deck keys `t`, `wap`, `carriage` and `wall`, and the site option `DSM_NEAR`; Y83, Y84 and H54 regenerate byte-identical. The package builds (exit 0). Not seen in the sim. Details: `reference/L113-highway-14-highway-21/HANDOFF-T2.md`.

## 2026-12-14 H54 built

H54 Highway 14 / Henday is modelled by `tools/site_h54.py`, a configuration for `tools/interchange.py`. It has the five 2007 weathering-steel decks of Alberta 85071-1 to -5: the two Henday decks over the Highway 14 S-E ramp and the CN Camrose Subdivision, the 14 East and 216 West connectors over the same ramp and railway, and the 216 West connector over both Henday carriageways. Spans, clear roadway and girder type come from the Alberta export, and the posted clearances from the 2013 inspection forms. Deck tops are within 0.15 m of the 2018 DSM. The S1 pier is set on N1's pier line between the railway and the ramp (`a0`). The report's 3.3 m soffit figure for E1 is a sampling artefact at the abutment toe; the real clearance over the track is about 5.6 m. Assumed: girder depth (span / 22, capped at 2.6 m; the haunches are not drawn), girder and column counts, column sizes on -1 to -4, and the clearances that are not published. Details are in the `site_h54.py` docstring and `reference/H54-henday-highway-14/NOTES.md`. The package builds with it (exit 0, the L113 build). Not seen in the sim.

## 2026-12-14 Y85 built: Highway 16 complete from the river to Bremner

**LiDAR outside the City (checked 2026-12-14).** Of the open 1 m LiDAR projects in NRCan's HRDEM bucket (`canelevation-dem`), only `NRCAN-Edmonton_2018-1m` covers Highway 16 from the river to Bremner. AB-Lamont_2023, NRCAN-Lamont_2014, AB-St_Albert_2018 and NRCAN-Gibbons_2015 do not. `fetch-site-data.py` already fills the City clip from it, and the H50, Y82 to Y86 clips are complete (at most 0.017 % of cells empty). No newer open survey of this stretch was found. Alberta's own provincial LiDAR holdings were not found in the open bucket. The real gap on the county side is the aerial: the City 2019 orthophoto is blank east of the city limit (H50 south-east, Y85, Y86).

Y85 Yellowhead / Clover Bar Road is modelled by `tools/site_y85.py`: Alberta 76646-1 and -2 (1968, three box-girder spans), each drawn with its off-ramp lane. Its abutments are measured on the 2018 LiDAR (`a0`). The package builds (exit 0). Not seen in the sim. Details: `reference/Y85-yellowhead-clover-bar-road/HANDOFF-T2.md`.

With R316, R317 and R318 (the river), Y82, H50, Y83, Y84, Y85 and Y86 (Bremner), every Highway 16 structure from the North Saskatchewan to Highway 21 is modelled. The shared code is `tools/interchange.py`; a new site is a short configuration file (chains, roads under, decks with their Alberta spans). Site options added on the way: `rail` (chains and decks), `shoulder`, `ways`, `shift`, `a0`, `DECK_REF_PCT`. None has been seen in the sim.

## 2026-12-14 Y84 built

Y84 Highway 16 / Sherwood Drive is modelled by `tools/site_y84.py`: Alberta 76647-1 (2016), two 40.85 m spans on a median pier, drawn as the two Sherwood Drive carriageways and the Trans Canada Trail. Deck tops are within 0.2 m of the 2018 DSM. The package builds (exit 0). Not seen in the sim. Details: `reference/Y84-yellowhead-sherwood-drive/HANDOFF-T2.md`.

## 2026-12-14 Y83 built

Y83 Yellowhead at Broadmoor is modelled by `tools/site_y83.py` (a configuration for `tools/interchange.py`): the seven 2016 decks of Alberta files 76339, 76649 and 76648-7 as nine decks, with Highway 16 and the Broadmoor ramps joining H50 at lon -113.3365. Deck tops are within 0.2 m of the 2018 DSM. The package builds (exit 0). Not seen in the sim. Details: `reference/Y83-yellowhead-broadmoor/HANDOFF-T2.md`.

## 2026-12-14 Y82 built

Y82 Yellowhead / 17 Street is modelled by `tools/site_y82.py`. H50's code now lives in `tools/interchange.py`, and each Highway 16 exchange is a configuration for it; the module gained railway chains and ballasted rail decks for Y82. The model holds both 17 Street decks, B142 and B133, and the three CN rail bridges. **The City closed both 17 Street decks on 2026-10-22 and is replacing them:** B142 is being demolished, B133 comes down in 2027, and the replacement decks follow in 2028. William asked (2026-12-14) to keep both closed decks in the model for now; remove them when the replacements open. The package builds (exit 0). Not seen in the sim. Details: `reference/Y82-yellowhead-17-street/HANDOFF-T2.md`.

## 2026-12-14 H50 built

H50 Henday / Yellowhead east is modelled by `tools/site_h50.py`: the twelve 2016 decks of Alberta files 76652, 76650 and 78972, with the two steel flyovers NW2-6 (five spans, 315.6 m) and SE-7 (six spans, 415.5 m), and eleven road chains. The structure data come from the Alberta Structure-Export.csv (spans, girder type, clear roadway, clearance), which the November brief could not reach. The rail lines through the middle are the CPR (south decks) and CN's Clover Bar yard (north decks). Deck tops are within 0.4 m of the 2018 DSM. The package builds (exit 0). Not seen in the sim. Details, what is assumed, and the sim checks are in `reference/H50-yellowhead-east/HANDOFF-T2.md`.

## 2026-11-25 automatic LODs on every model

Every model except B262 had one LOD. A 60,000-vertex chunk (R306, R302, H27, H39, H52, T127) was not drawn until it filled about 24 % of the screen height on High, and Walterdale (17,800 vertices) not until about 7 %. `bridgelib.save_chunks` now gives every chunk over 1,000 vertices automatic lower LODs of 10,000, 2,500 and 950 vertices (its largest polygons, undersides dropped first). B262 keeps its hand-built LODs. Every model now ends in an LOD under 1,000 vertices. The full-detail models are unchanged; only the ModelInfo XMLs and the new `_lod` files are new. Built (exit 0), not seen in the sim. Check that the big bridges stay in view from the downtown approaches and that the LOD switches are not distracting. Details: `MODEL-NOTES.md`, "Standard practice: LODs and draw distance".

## 2026-11-25 B262 and B276 fixes from the sim

William's sim checks, and the fixes. All are built (exit 0) but not yet seen in the sim again.

- **B262 z-fighting from above.** The parapet caps on the south mass, the north mass and the back wing were solid boxes, and their tops lay in the roof plane (800 m2 of coplanar faces). They are now edge parapets that rise 0.4 m above the roofs. A coplanar-face check finds none left.
- **B262 popped in at about 0.5 nm.** MSFS 2024 holds a model back until it fills a share of the screen set by its vertex count, and B262 had one 11,000-vertex LOD. It now has three LODs: 11,072 vertices (minSize 4), 6,104 (2) and 696 (0). The last has no vertex floor, so the tower should stay in view past 5 nm. `bridgelib.save_chunks` takes `lods` now. **This is standard practice for every model from here on**: `MODEL-NOTES.md`, "Standard practice: LODs and draw distance".
- **B276 chapel bay ("left portico").** The bay was a rectangle, but the OSM bump narrows toward the front. The low roof's splayed walls and its bronze fascia showed through the bay's sides and face, the bay ran 0.8 m into the chapel, and the entrance canopy ran 0.3 m into the bay. The bay now follows the bump and stops at the chapel's front wall. The canopy's west edge follows the bay wall, and the fascia skips the bay.
- **B276 trees too large.** The stock trees stood at their own size, 18 to 62 m. Each is now scaled to its 2018 crown height (scale 0.22 to 0.92). Sizes are from the vegetation package's `bglindex.bout` (see `MODEL-NOTES.md`).
- **B275 Sir William Place** is already in the sim and is not modelled (moved to `PRIORITY.md` section 9).
- To check in the sim: B262's roof from above and its far-view LOD switch, the B276 front, and the tree heights.

## 2026-11-24 B276 built

B276, the Latter-day Saints church at 9010 85 Street NW (across from B262), is modelled by `tools/site_b276.py`. Details are in `reference/B276-lds-church-85-street/NOTES.md` under "Model".

- **Plan:** OSM way 322965284.
- **Heights:** 2018 DSM minus grade. Wings 3.3 m, cultural hall 7.2 m, chapel 7.8 m, spire 15 m plus an estimated needle to 18.6 m.
- **Form:** from the owner's photos.

It is the first site in this package with these features:

- **Night lighting.** `bridgelib.BMesh.mat` selects night-only emissive materials (`bridgelib.NIGHT`, plus CYXD's `glow`). `BMesh.lights` adds `ASOBO_street_light` nodes, as in H28. Models without either are written exactly as before; a full regeneration left every other model unchanged.
- **Placed library objects.** A site's `objects` (stock MSFS trees here, GUIDs from `fs24-asobo-modellib-vegetation`) go in the placement block at ground level.
- **Car parks:** from the 2015 site plan and the 2019 aerial.
- **Clearing:** a parcel-wide exclusion removes the sim's own trees and buildings.

A new palette swatch, `BUFF` (index 54), took the first padding slot.

The package builds (exit 0, `_RPTErrors.xml` empty). Not seen in the sim. To check there:

- The lights shine the right way (down from the canopy and wall packs, up at the spire and chapel).
- The emissive levels.
- The stock tree sizes against the 2018 crown heights.
- That cars fill the curved front rows sensibly.

## 2026-11-23 B262 built

B262 Holyrood Gardens tower ("The Beacon Apartments at East Junction", 9009 85 Street NW) is modelled by `tools/site_b262.py`. It is the first building in this package that is not a bridge or station. Plan: OSM ways 1221215089 (the tower square, 26 levels, 86 m) and 1209666933 (the outline with the six-storey back wing). Form and colours: the developer's 2018 rendering. Ground: the 2018 DTM, fetched for B262 with `fetch-site-data.py`. The package builds (exit 0). It has not been seen in the sim. Details are in `reference/B262-holyrood-gardens/NOTES.md`.

## 2026-11-23 H30 built

H30 Whitemud Creek arch is modelled by `tools/site_h30.py`. It is not a deck: the Henday runs on fill, and the creek and a path pass under it through a 20 m semi-circular arch tunnel. The model has:

- the shell, cut to a D at each portal and holed for the 14 m oculus in the median;
- walls, beams and white collars;
- stepped retaining walls;
- the path bridge on crosshead piers;
- flatten polygons so the terrain does not fill the openings.

The highway itself is left to the sim's terrain and road. The centre is 53.4286, -113.5630, 2.2 km south of the old estimate. Heights are from the 2018 LiDAR (`reference/H30-whitemud-creek/elevation/h30-samples.json`). The package builds (exit 0) once Gaming Services was restarted; it has not been seen in the sim. Details and the sim checks are in `reference/H30-whitemud-creek/HANDOFF-T2.md`. `bridgelib.preview` had its depth sort inverted for the height term (high views drew low faces on top); it is fixed. This changes previews only, not models.

## 2026-11-23 T127 / P157 built

T127 Davies guideway and P157 Davies station are modelled by `tools/site_t127.py`. It has:

- U-trough girders on Y piers;
- column piers where the tracks spread;
- retained fill at both ends;
- the station on its OSM footprint: centre platform, glazed band, barrel roof with a timber soffit, glass ground floor.
- the park-and-ride lots: asphalt, flattened terrain and CYXD-style `<CarParking>` rows.

Piers and heights come from the 2018 LiDAR, which caught the piers standing before the girders. The package builds (exit 0). It has not been seen in the sim. Details and the sim checks are in `reference/T127-davies/HANDOFF-T2.md`.

## 2026-11-23 H27 / H28 built

H27 Calgary Trail / Gateway (19 decks, including the four CCE trellis structures and the curved 2 South flyover) and H28 Blackmud Creek arches (three open-spandrel arch structures) are modelled by `tools/site_h27.py`, `tools/site_h28.py` and the shared `tools/henday.py`. The package builds (exit 0). Neither has been seen in the sim. H28 is at 53.4348, -113.5134, 1.5 km west of where the brief placed it. Details and the sim checks are in `reference/H27-calgary-trail-gateway/HANDOFF-T2.md`.

## 2026-11-23 model checks

Corrected to the official Alberta bridge records (Structure-Export.csv, the same source as the 2026-11-23 search): R316 Beverly to file 77132 (commit `c3502ce`: five spans, 320.1 m, 19.2 m deck, piers moved) and R317 Clover Bar to file 02032 (commit `19e11a9`: the present bridge is the 2001 five-span girder, 320 m; the 1953 truss was removed). The R317 model was rebuilt; the R316 pier check was done in plan (`tools/overlay.py r316`: the deck lines up, the piers cannot be seen from above).

Checked against 2018 data and the sources, notes only: H52 (`3b86dda`, the layout matches the 2013 Alberta update; the name "Sherwood Park Cloverleaf" is kept as a project key but is partly wrong for the 2016 interchange), H39 (`8677f2f`, the NW leg opened 2011; nine of ten decks within 0.2 m of the 2018 DSM, EN3-14 is 0.45 m below its median), R302 (`d5f5866`, spans and piers match the 2008 PIEVC report; the model differs in continuous spans 3 and 4, girder-line count and cap type, all left as they are).

The palette: `bridgelib.py` now cuts the shared palette back to the 32 CYXD swatches (commit `d66dc9f`). The CYXD palette had grown to 41, so bridge swatches had moved and every bridge recoloured on each run. The generated palette is byte-identical to the committed `bridge_palette.png`. R316 and R317 had been built with the moved swatches, so their texture coordinates are corrected in the same commit.

Not committed: the working tree still holds the generator's output for the other bridge sites (positions and normals changed by the 2026-11-23 elevation refetch: F256 by 32 positions and 484 normals). It needs a decision before it is committed or discarded, and the build compiles it.

## 2026-11-23 reference data (no model changes)

`fetch-site-data.py` was fixed to fill the AB-Edmonton-1m nodata cells from NRCAN-Edmonton_2018-1m, and all 29 reference folders with a `geometry.json` were refetched. The 2018 DEM tifs and 2019 aerial jpgs are now on disk for every folder (gitignored). The gitignored data is about 290 MB of DEM and 116 MB of aerial. `analyze-elevation.py` was rerun. The only change to `ELEVATION.md` is added rows: H39, H52, R302, R316, R317, R318, W337 and Y86 now have deck heights. None of the figures for the existing 21 sites moved. The eight new sites are not in `PRIORITY.md` and have no models. `BLOCKERS.md` is updated to match. The git diff on `ELEVATION.md`, `data/elevation-summary.json` and the `ortho-2019.json` bounds files is not committed.

Street photos (Mapillary) are in `street/` for every reference folder except Z125 (none within 250 m) and T127/H27 (the other session's folders). Committed as `08b8350`. Six frames per folder, with fewer where Mapillary had no more within 250 m: R311 4, R316 4, W337 4, R317 5, R302 5, N260 5, T135 1. A re-query on 2026-11-23 found no frames for N260 and six different frames for R308 (already six committed, so nothing changed). A check of the staged 2048 px sets found no committed image that a larger copy would have replaced. Open-licence photos were added for H30 (Commons, CC BY-SA 2.0, Henday over Whitemud Creek). G116, G119, H39, H52, T131, T133 and Y86 still have none. The Commons and web searches found no photo of those structures under an open licence. The Henday Yellowhead photos on Commons are of the east interchange in Strathcona County, not H39.

## Next

1. Open the sim and look: terrain clipping at piers, the datum, the High Level ridge (`MODEL-NOTES.md`, last section). Then fix what shows, by changing the site modules and rerunning `tools/gen_bridges.py`.
2. `build.bat bridges` (clear `gamingservicesui` and `gamelaunchhelper` first if it says NO BUILD), then `python -I scenery-edmonton-bridges/tools/make_layout.py` if `Packages/.../layout.json` is missing.
3. Next boxes in `PRIORITY.md`: the rest of section 3 (the Yellowhead exchanges west of the river; the east side, Y82 to Y85, was done 2026-12-14), then the rest of section 4 (R304 Groat and its ravine decks were done 2026-12-25). Tier 2 sites R316, R317, R318, R302, Y86, Y82, Y83, Y84, Y85, H52, H39, H50, H27, H28, T127 (with P157), H30, H54, L113, M112 and H53 are modelled (ticked in `PRIORITY.md`); none has been seen in the sim.
4. Night lighting and transparent glass are not done for any model.

## 2026-10-19 changes (built, exit 0; not seen in the sim)

From the in-sim review. All of it is generated by `tools/gen_bridges.py`; the new modules are `tools/terrain.py` and `tools/approach.py`.

- **Tree exclusion**: every exclusion polygon now also sets `VegetationDensity` / `VegetationScale` 0, `ExclusionFlags` 7 and `ExcludeRocks` (attribute GUIDs from `PackageSources/airport-2fa2-belleview/sceneries/2FA2.xml`). Covers all bridges, the Valley Line R305/R310/P152 and the new K209 track.
- **Terrain polygons** (`terrain.py`): a flatten polygon at river level over the river run of each span (R302, R305-R311, R316-R318) and for the Groat Road Bridge (R304, modelled since 2026-12-25); this should remove the ground "curtain" / strip under the decks (Groat, James MacDonald, Walterdale old-bridge land-fill). The river run is the stretch of the 2018 bare-earth profile within 1.5 m of its lowest sample. `grass` polygons (the CYXD "Grass over construction" material) cover the footprint over land to hide paths in the aerial under the decks. P152 is flattened to its platform level (station was buried). The 1913 Walterdale truss is cleared with an estimated strip 12-48 m west of the road way (`EXTRA` in `terrain.py`; no geometry survives, adjust from the sim).
- **Landable**: the model material carries `ASOBO_tags` Collision + Road, so every bridge is solid.
- **Lanes**: James MacDonald (3 lanes per one-way carriageway), Low Level (2 per span) and Walterdale (3) have dashed white lane lines, no yellow centre line. Dawson (two-way) keeps its yellow line.
- **Low Level**: both spans (truss and floor) in the sea-green swatch.
- **Approaches** (`approach.py`): N258 (Grierson), N259 (Rossdale / McDougall Hill), the N260 decks and Dawson (west end 150 m, east end 70 m) carry the road on from the deck end along the connecting OSM way (else straight on), moving at most 6% towards the LiDAR ground and ending in a 4:1 grass embankment.
- **Switched off**: B255 Hotel Macdonald (dropped from `ORDER` in `gen_bridges.py`, neither placed nor excluded) and the four B254 pyramids (`PYRAMIDS = False`; the greenhouses stay).
- **K209**: Valley Line track Muttart to Strathearn, two tracks, 1.6 km, ballast + rails + catenary, heights from `reference/P152-muttart/elevation/track-to-strathearn.json` (2018 LiDAR sampled along the OSM ways).
- **F256 funicular**: lifted up to 1.2 m at the top; the tree exclusion clears its footprint.

Not done: replacing the Walterdale construction in the aerials (no newer imagery fetched), and the cars that drive down the bank and across the river bed (the sim's traffic follows its own road layer on the terrain; no scenery setting known). If the flatten / grass polygons misbehave in the sim, remove the `terr` block in `gen_bridges.py` or the `kind` in `exclusions.polygon_xml`.
