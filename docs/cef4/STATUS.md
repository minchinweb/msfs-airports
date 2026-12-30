# CEF4 / Airdrie with its wartime triangle: status

**FlightSim.to (2026-12-30):** not uploaded. Page text: [flightsim-to.md](flightsim-to.md). Pictures: 8 in `in-sim/listing/`. What is left: [flightsim-to-checklist.md](flightsim-to-checklist.md).

Project: `airport-cef4/airport-CEF4-airdrie-triangle.xml` (package `cardboardgt-airport-cef4-airdrie-triangle`, v1.0.0, released on GitHub 2026-12-27 as `cef4/v1.0.0`). Build: `.\build.bat cef4` (sim closed; see CLAUDE.md build notes). Worktree `D:\Code\msfs-airports-cef4`, branch `cef4`.

Deliberately a-historical: the 2002 paved runway and the 1940 triangle, usable together.

    py -3.15 -I airport-cef4/tools/gen_buildings.py    # the models
    py -3.15 -I airport-cef4/tools/gen_cef4.py         # rewrites CEF4.xml

## 1.0.1 (2026-12-27)

- The buildings are weathered (`tools/weathered.py`, shared with CYED, CYXD and H28).
- The thumbnail is a real picture. 1.0.0 went out with the "Placeholder" one.
- **Ground under the runways.** In 1.0.0 nothing shaped it, so the sim's own terrain rolled under them. `ground_xml()` now lays a `<Rectangle>` on each runway, with heights from NRCan's 2020 LiDAR (`fetch_lidar.py`; the knots are `GROUND` in `gen_cef4.py`). The old runways skip today's ditches and mounds. Worst bump over 150 m, measured in the sim:

  | Runway | 1.0.0 | 1.0.1 |
  |---|---|---|
  | 12/30 | 0.46 m | 0.01 m |
  | 04/22 | 0.30 m | 0.07 m |
  | 10/28 | 0.30 m | 0.10 m |
  | 16/34 | not measured | 0.14 m |

  04 rises to 1112.64 m at 570 to 630 m because today's taxiway crosses there at that height.
- **Night lights** (William's request): green and red end bars and strobes on 12/30 only. The sim draws the end bars on any runway with edge lights, even with `endLights="FALSE"`, so `unlit_xml()` puts a light-removing box on each old end. The 1978 guide's strobes on 10 are left out; its VASIS stays. Picture: `in-sim/v1.0.1/night-lights.jpg`.

## 2026-12-27: first version

### Seen in the sim (2026-12-27)
- Good: 12/30 on top of the worn asphalt with no gaps; all eight starts and all stands listed; tie-downs on the grass; the wartime buildings; at night the old runways' lights, with none on 12/30's paving and 12/30's own edge lights unbroken.
- In the sim's data: C1 once, at 399 kHz; one NDB approach to 30, with one transition.
- C1 tunes on the Cessna 152's ADF (WBSim), with a strong signal and the needle on the station.
- The rotating beacon: a white flash every 2.5 s at night from our own mast (`cef4_beacon`, light from `tools/model_lights.py`). A bare `<Beacon>` element draws nothing; CYED uses the SDK's mast instead. The tall red mast by the hangar is the sim's own and dark at night.
- All six approaches listed (NDB 30, NDB-A, NDB-B, VOR/DME-C, RNAV 12 and 30). The world map lists the starts in the file's runway order.
- The yard in `Groud_sand`, and the beacon mast with its trees cleared: both good (`in-sim/wartime-buildings.jpg`).
- **Bumps in the yard:** the sim's ground had lumps 1.5 to 3 m high there, about where trailers and piles stand now. `yard_ground_xml()` levels it to its own west-to-east profile (`YARD_GROUND`); measured after on a 15 m grid, within 5 cm everywhere. A `<Rectangle>` does nothing to the ground without `surface="{47D48287-3ADE-4FC5-8BEC-B6B36901E612}"` (the SDK's LFPG sample has it); `forceElevation="TRUE"` and `ExcludeSecondaryHeightmap` on the yard polygon went in at the same time and were not tried apart.
- Yard surface: stock `Runway_Gravel` drew as a dark see-through lattice. Of eight others compared side by side, `Groud_sand` (plain tan) fits best. SandBeach, Taxi_Sand and RockyGround01 are paler and pinker, Gravel01 has coarse stones, Taxi_Gravel is grey, GravelGround01 near black and Ground_Soil brick red.

### Pre-release checks (2026-12-27), all passed
- All six approaches stepped through at their published heights: courses within 0.1 degree, never under 530 ft above the ground on the NDB and VOR ones, ADF needle on C1.
- The old runways are surface type 4 (asphalt) to the sim. All three rolled at 50 kt, steepest 1.3 %. Braking on snow: 0.15 and 0.24 g at 60 % and 75 % pedal, against 0.17 and 0.25 g on 12/30.
- VASIS on 10: white over white high, one of each on the 3 degree path, both red low. Strobes flash on 10 and 28.
- The three NDB procedure-turn transitions showed a blank name in the EFB; now `name="C1"`, seen in the EFB (`Transition` takes an optional 5-character name). The turn loads as PROC. TURN. The EFB does not draw it; by the leg data it is on the north-east side of the final course (84 degrees magnetic out).
- The sim's stock "Black Striped" Cessna 152 is a tail-dragger: it flips under full brakes, which spoils braking tests. Use 75 % and full up elevator.

### Runways
- 12/30: the sim's position, length and width (4,976 x 95 ft; published 5,000 x 100), high edge lights and REILs as in the sim, no PAPI. Changed from the sim: asphalt instead of concrete (published), painted numbers, threshold and centreline (the sim lists none), right-hand circuits on 30, and threshold/end lights (the sim lists none; the Canada Flight Supplement has them).
- 04/22, 10/28, 16/34: measured on the aerial, where the old pavement still shows: 60.73, 120.46 and 180.00 true. The corners come out 905, 916 and 906 m apart; the 1942 length is 907 m (2,975 ft), used for all three. "All hard surfaced" in the RCAF manual (c. 1942), "Runways asphalt" in On Track (1978). First built in grass; worn asphalt since, at William's request. Right-hand circuits on 22, 28 and 34 are from On Track.
- The numbers are the wartime ones (variation then 24 E). With the sim's 13.12 E the magnetic headings are 048, 107 and 167.
- Every runway draws at the same priority (SDK), so the old ones are `transparent` and their asphalt is an apron cut out around the paving, with 2.5 m under its edge and a soft edge of its own.
- Material: stock `Asphalt_Dark_Cracked` {AE14A34B-FB53-44E1-B70F-96F01E163686}. The stock names are in Airport Design Editor's `materialsLib.dat` (MSFS 2020); the 2024 SDK's KALO sample uses this one. If it is too dark, try `Asphalt_White_Cracked` {AD658994-EB66-49E1-9005-05B9997A0262}, which is not confirmed in 2024.
- New runway: asphalt, from the aerial too (five paving lanes with long seams, dark patches, no slab joints).
- Taxiways and stands are the sim's, in stock `Taxi_Asphalt`. The {85D02B2B-...} used on CYXD and CYED "for asphalt" is `Taxi_Concrete` in that list. Undrawn links at the triangle's corners let ATC route to the old runways.
- The flying club's ten stands (7 to 16) are grass tie-downs, as on the aerial: no paving, a block and rope for each wing and the tail, noses to the lane. The sim's lane was 25 m wide and covered them; it is now 15 m, moved 4 m north to the real edge.
- Trees and buildings are cleared on the strips and 200 m past their ends.

### Circling NDB and RNAV (fictional, 2026-12-27)
- Our waypoint names start with AR (Airdrie), not C: nearly every Canadian airport code starts with C (William, 2026-12-27).
- NDB-A from the north, inbound 167 magnetic (old runway 16's line), and NDB-B from the east, inbound 228 (22's line). Same altitudes, turn side and missed approach as NDB 30; circling minimum 4,200 ft, the 1978 circuit height.
- RNAV (GNSS) 12 and 30, LNAV and LPV, 3 degrees: 10 NM fix at 5,500 ft, final fix 4.7 NM out at 5,200. Missed: to C1, as the NDB.
- VOR/DME-C, circling: Calgary's YYC (116.7) at 6,000 ft, radial 328 outbound (the sim gives YYC a 20 degree declination), ARCVF at 4 DME, 5,000 ft, minimum 4,200, missed approach point over the field at 9.1 DME. YYC stands 5 NM east of Calgary International, so the track stays about 3.5 NM east of its nearest runway (17L/35R). It is the only VOR near Calgary in the sim; Springbank's YBW (108.6, west) is only in older data.
- An `<Approach>`'s `heading` is TRUE in the SDK's KBOS sample (the legs are magnetic); ours follow that here. CYED's own, CYXD's, CEE6's and H28's still have it magnetic; effect unknown.
- The sim's own CEF4 has no approaches.

### NDB runway 30 (fictional)
- C1 is on the field, 235 m north-east of 12/30 near its 12 end, 0.76 NM past 30's threshold, and is the missed approach point. Moved on 2026-12-27 to where the 1978 chart draws it (51.26946, -113.93794, good to some 20 m); before that at 51.2653, -113.942.
- Runway 30, because its approach comes in from the south-east, clear of the finals for Calgary's 17s; the turn and hold are on the north-east side, away from Calgary.
- Beacon at 5,500 ft, outbound 129, procedure turn within 10 NM, inbound 309, AR30F (5 NM from C1) at 5,000, minimum 4,140, missed 4,500 then right to C1 at 5,500 and hold. The final course is 4.4 degrees off the runway and meets its centreline 1 NM out.
- Minimum: highest ground 3,678 ft within 2 NM of the first 5 NM of the final, plus 100 ft of trees and 350 ft. Procedure turn: 3,757 ft within 8 NM of the course. OpenStreetMap shows several masts of unknown height 6 to 10 NM out on that side, so 5,500 leaves 1,740 ft above ground.

### Buildings (`gen_buildings.py`; photos in `building-photos/`)
- One wartime hangar, not two. The RCAF manual's plan (c. 1942) has one, marked "CT" (control tower), at the end of the taxiway. It is the white-roofed half of today's factory (OpenStreetMap way 746276793): shingles, six tall windows a side, tower on the south corner. The grey half fills the ground its doors open onto in the 1960s photo, so it is later. C. W. Simonsen's history (from the wartime mechanic Bert Sharp and the later owner Gwen Conroy) says the same: one hangar, one H-hut and three service buildings at first, five more buildings in August 1942, and a "new" factory attachment at the doors. The second hangar other pages mention was not found.
- Hangar 34.6 x 39.8 m, doors at both ends (the 2023 photo from the north-west shows the second header), facing 120 and 300 true. Height 10.75 m from OpenStreetMap; the tower (gallery at 11.3 m, 15 m to the roof) and door height are scaled from the 1960s photo. Guessed: colours of the doors, the tower's floor plan above the stub that is left.
- The long hut is the administration building of August 1942 (48 x 7.1 m; aerial, 2004 photo, no. 1 on the 1942 site map).
- C1 aerial and hut: form assumed. A copy of EB's mast at Namao, which was measured; no picture of C1's was found.
- The rest of the 1942 station, placed from `building-photos/simonsen-1942-survey-map.jpg` scaled on the hangar (which puts the runways' east corner within about 6 m of the aerial; the 1940 H-hut falls on old concrete that still shows):
  - two H-huts, airmen's quarters, gate hut, pump house: plans from the maps, dark shingle walls from the 1940s photos, heights assumed
  - garage: gable and lean-to as in the 2023 photo; doors and the separate vehicle building's form assumed
  - water tank: the one still standing. The survey marks a round item 22 m north of it
  - bomb sheds: sizes and spacing from the 1940 blueprint. Their place is Simonsen's mark on the survey, good to about 50 m. The blueprint's tie (1,838 ft, S 50 35 W of a section corner) does not lead there from any corner on today's roads. They are in what is now farmland
  - the present factory, storage and RV yard (239 by 351 m, `YARD`) is cleared of the sim's buildings and trees and covered with stock `Groud_sand`, because its trailers, lumber and roofs show in the aerial picture (2026-12-27). The compound's roads are not drawn
- The factory at the doors is excluded and paved over. The modern hangars are the sim's.
- Archived site plans, not looked at: https://heritage.canadiana.ca/view/oocihm.lac_reel_c5883/3 (Library and Archives Canada reel C-5883).

### The 1978 guide (On Track, `reference/on-track-1978-airdrie-1.jpg`), item by item
| Item | Here |
|---|---|
| Runways asphalt; right-hand circuits on 22, 28, 34 | yes |
| Circuit height 4,200 ft ASL or below | yes, 550 ft above the old runways; 12/30 keeps 1,000 ft |
| Low-intensity runway lights | yes, on all three (the guide does not say which), with threshold lights |
| Runway identifier strobes | yes, on 10/28 (runway assumed: it was the one kept open in winter) |
| VASIS runway 10 | yes: two bars, left side, 3 degrees (layout assumed) |
| Rotating beacon, windsock | yes, at the chart's star and narrow tapered symbol (read as the windsock) |
| C1, 399 | yes, at the chart's symbol, moved 17 m south off a road |
| Monitor 122.9 | yes, the sim's |
| Fuel 80 and 100 | 100 and jet A, as in the sim; there is no 80 |
| Elevation 3,651 ft | the sim's 3,650 |
| 2,918, 2,926 and 2,914 x 100 ft | no: the 1942 length, 2,975 ft, which fits the corners on the aerial |
| Fence, east and north of the hangar | no: it crosses today's storage yard |
| Row of small buildings south-east of the hangar | no: only the hangar and hut are modelled |
| Customs, telephone, snack bar, repairs, rentals | nothing to model |

The old runways' lights would stand on 12/30 where it crosses them, so two `LightSupport` boxes with `excludeLights` (as in the SDK's KALO sample) remove those. They stop 1 m inside 12/30's own edge lights.

### Open
- C1 was moved here from `airport-canada-historic-navaids` on 2026-12-27, as XD was for CYXD. Rebuild both packages together, or it exists twice.
- C1 is listed as an HH beacon with 75 NM range, kept here. High for a one-letter-one-number (private) beacon.
- Thumbnail is the grey placeholder; no pictures yet. Linked into Community from `D:\Code\msfs-airports` on 2026-12-27.
