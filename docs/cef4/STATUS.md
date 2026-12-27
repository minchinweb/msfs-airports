# CEF4 / Airdrie with its wartime triangle: status

Project: `airport-cef4/airport-CEF4-airdrie-triangle.xml` (package `cardboardgt-airport-cef4-airdrie-triangle`, v0.1.0). Build: `.\build.bat cef4` (sim closed; see CLAUDE.md build notes). Worktree `D:\Code\msfs-airports-cef4`, branch `cef4`.

Deliberately a-historical: the 2002 paved runway and the 1940 triangle, usable together.

    py -3.15 -I airport-cef4/tools/gen_cef4.py     # rewrites CEF4.xml

## 2026-12-27: first version. Builds (exit 0); NOT yet seen in the sim

### Check in the sim first
1. 12/30 is drawn over the grass where 04/22 and 16/34 meet it; no gap or grass on the paving.
2. The stripes run along each strip (apron `heading` in radians, copied from how H28's look).
3. All eight runway ends are offered as starts, and a landing on the grass behaves like grass.
4. C1 (399 kHz) tunes and identifies, once only.
5. The NDB approach to 30 is listed with its C1 transition, and the procedure turn goes north-east.

### Runways
- 12/30: the sim's position, length and width (4,976 x 95 ft; published 5,000 x 100), high edge lights and REILs as in the sim, no PAPI. Changed from the sim: asphalt instead of concrete (published), painted numbers, threshold and centreline (the sim lists none), right-hand circuits on 30, and threshold/end lights (the sim lists none; the Canada Flight Supplement has them).
- 04/22, 10/28, 16/34: measured on the aerial, where the old pavement still shows: 60.73, 120.46 and 180.00 true. The corners come out 905, 916 and 906 m apart; the 1942 length is 907 m (2,975 ft), used for all three. They were hard-surfaced in the war; grass was asked for.
- The numbers are the wartime ones (variation then 24 E). With the sim's 13.12 E the magnetic headings are 048, 107 and 167.
- Every runway draws at the same priority (SDK), so the old ones are `transparent` and their grass is H28's striped aprons, cut out around the paving.
- Taxiways and stands are the sim's. Undrawn links at the triangle's corners let ATC route to the grass.
- Trees and buildings are cleared on the strips and 200 m past their ends. Nothing else is modelled: no wartime hangars, no beacon mast.

### NDB runway 30 (fictional)
- C1 is on the field, 270 m south-west of 12/30, so it is the missed approach point. Its longitude is only known to 0.001 degree (70 m).
- Runway 30, because its approach comes in from the south-east, clear of the finals for Calgary's 17s; the turn and hold are on the north-east side, away from Calgary.
- Beacon at 5,500 ft, outbound 119, procedure turn within 10 NM, inbound 299, CE30F (5 NM from C1) at 5,000, minimum 4,140, missed 4,500 then right to C1 at 5,500 and hold. The final course is 5 degrees off the runway and meets its centreline 1 NM out.
- Minimum: highest ground 3,678 ft within 2 NM of the first 5 NM of the final, plus 100 ft of trees and 350 ft. Procedure turn: 3,757 ft within 8 NM of the course. OpenStreetMap shows several masts of unknown height 6 to 10 NM out on that side, so 5,500 leaves 1,740 ft above ground.

### Buildings (not started; photos in `building-photos/`)
- Two wartime hangars side by side, about 4,300 m2 with their lean-tos, 10.75 m high in OpenStreetMap (way 746276793, "Alberta Pallet Company"), square to 10/28. Dark shingle walls, tall windows, sliding doors with a band of glazing. The control tower stood on a corner of one: three storeys of shingle, a railed gallery, a glazed cab. The gallery and cab were gone by 2004.
- A long gabled hut beside them (2004: pink-white siding), another leaning hut (2004), and the arched hangar at the end of the taxiway (way 741423303; age not known).
- One source has the second hangar added in 1943.

### Open
- C1 was moved here from `airport-canada-historic-navaids` on 2026-12-27, as XD was for CYXD. Rebuild both packages together, or it exists twice.
- C1 is listed as an HH beacon with 75 NM range, kept here. High for a one-letter-one-number (private) beacon.
- Thumbnail is the grey placeholder; no pictures yet. Not linked into Community.
