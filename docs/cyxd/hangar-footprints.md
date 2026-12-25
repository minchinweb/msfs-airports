# CYXD hangars: footprints and method (2026-10-12, reviewed 2026-10-22)

Footprints for the hangars below, with how each was found. The per-building reasoning and photo sources are in each `hangarNN-photos/SOURCES.md`; the user corrections that fixed the numbering are in `street-view-review.md`. There is no Hangar 9 model or photo (the old "Hangar 9" photos are Hangar 8).

`airport-cyxd/tools/hangars.py` builds Hangars 3 (+ tan annex), 4, 5, 6, 7, 8, 11, 14, 15, 16 (Aerocentre / Shell), 18, 19, 20, 21, 25, 30, 38, 39, 40, the dark-blue hangar north of Hangar 3, the 1938 hangar and the north complex.
`gen_buildings.py` calls `hangars.place()`; run `python -I airport-cyxd/tools/gen_buildings.py` from the repo root to regenerate.

## Where the footprints come from
- **Google Earth could not be used** (no way to pull imagery from it here). Instead I used Esri World Imagery **Wayback 2014-02-20** tiles
  (release 10; summer imagery with every hangar still standing, zoom 17, about 0.7 m per pixel) as the ca. 2010-2014 aerial. A 2017 release (zoom 19,
  0.18 m per pixel) was used to check roof shapes where buildings still stood. The imagery is copyright Esri / Maxar and is used here as measuring
  reference only; only small annotated crops are kept in `footprints/`. Do not redistribute them.
- **OSM history**: the outlines OSM held in 2016 (Overpass `[date:"2016-01-01T00:00:00Z"]`) fit the 2014 imagery to a few metres, so each hangar is the minimum
  rotated rectangle of its 2016 OSM way (centre, long-axis bearing, size). Present-day OSM has only Hangar 14; the rest were removed after demolition.
- **Hangar 18** is in neither: it was traced by hand from the 2014 imagery (`footprints/hangar18-tower-frame.jpg`, 10 m grid, tower frame rotated to heading 48).
- Pictures: `footprints/east-line.jpg` (Hangars 4 to 11), `footprints/west-38-39.jpg`, `footprints/north-west-complex.jpg` (the large red-roofed complex,
  built as `north_main` with four neighbours, see STATUS.md).

## Table
| Hangar | OSM way (2016) | Centre lat, lon | Heading (front) | Front x depth (m) | Confidence in which building it is |
|---|---|---|---|---|---|
| 4 | 325273554 | 53.573457, -113.508430 | 0 (N) | 33.5 x 71.1 | medium (order along the line, 71 m long axis N-S) |
| 5 | 325270299 | 53.572793, -113.508364 | 270 (W) | 53.1 x 43.3 | medium-high (street number 11936 109 St fits its distance from Hangar 11) |
| 6 | 325267780 | 53.572116, -113.508368 | 270 | 44.3 x 41.7 | medium-high (white roof, NW of the NAIT parkade). Measured 2026-12-24 on the 2017 aerial (zoom 20) |
| 7 | 325271251 | 53.571617, -113.508378 | 270 | 36.4 x 39.3 | medium-high (steel-blue roof, directly NW of the parkade) |
| 8 | 325268698 | 53.570358, -113.508293 | 270 | 66.3 x 52.9 | medium (the parkade stands just NE of it, as in the "8" photos) |
| 3 | traced (OSM 325273617) | 53.574674, -113.508541 | 90 (E, landside) | 75.0 x 18.3 (+ bump 10 x 6.2) | high (roundel in photos 38-45). Measured 2026-12-24 on the 2017 aerial (zoom 20); OSM says 76 m. The earlier 81.6 x 25.7 m included the shadow |
| - | 325272095 | 53.575646, -113.508354 | 180 (S) | 15.6 x 24.7 (+ west lean-to 4.7 x 11.3) | the dark-blue gabled hangar at 5 109 St; no number visible; the white south gable and door show in photo 38. Measured 2026-12-24 (2017, zoom 20) |
| - | traced | 53.575634, -113.509112 | 180 (S) | 16.8 x 16.3 | the tan building in the yard west of it (Street View 33 / 38 / 40, 2014; also seen there in 2007, 2010 and 2012; 2017 aerial); built before Sep 2007, use unknown |
| - | triangulated | 53.575103, -113.508237 | 0 | 1.6 x 3.0 | the white potassium acetate tank inside the 109 St fence (Street View 86 / 87 / 90 / 91, 2010) |
| 9 | none | - | - | - | **no photo, no footprint** |
| 20 | not in OSM 2016 | 53.569788, -113.521578 | 228 (SW) | 45 x 45 upper tier + 8-10 m lower tier | the Esso building (user), measured on the 2014 imagery; 150 m SE of the old terminal |
| 11 | 325268748 | 53.569251, -113.508228 | 0 (N) | 86.3 x 64.0 | high (same spot as the 1944 USAAF "T3" box; barrel-vault shadow on its north end; annexes) |
| 14 | 230718920 | 53.565714, -113.517130 | 90 (E) | 100.0 x 90.8 | high (OSM "Hangar #14") |
| 18 | traced | 53.568740, -113.519699 | 48 (NE) | 60 x 43 (+ rear wing) | medium (position from the 2014 imagery, 78 m NW of the tower) |
| 30 | 325241205 | 53.571359, -113.526870 | 138.5 (SE) | 47.4 x 33.2 (+ back annex 5.8, E-corner block 3.9 in front) | high (user brief; "30" roundels and KMC sign in the 2010 Street View, `hangar30-photos/`). Measured 2026-11-09 on the 2017 Wayback aerial (zoom 20, release 784), raw roof outline with no lean correction (a ground-level pad touches the front edge): hall 37.4 x 33.2, office strip 10.0 wide along the NE side ending 3.6 m short of the front. OSM 2016 has the same parts and sizes to 0.5 m but is ~4 m further NW (registration). `footprints/hangar30-2017.jpg` |
| 38 | 230718902 | 53.573308, -113.529714 | 138 (SE) | 68.8 x 64.0 | medium (see below); fits the 2017 aerial (checked 2026-11-03) |
| 39 | 230718901 | 53.574057, -113.528647 | 138 (SE) | 96.2 x 92.6 | high (user): the pale-blue double hall, adjacent to the olive Hangar 38 in photo 26; Hangar 40 is at its NW (left) end in photo 28. Re-measured 2026-11-03 on the 2017 Wayback aerial (zoom 19): OSM's 107 m includes a 9 m paved strip on the SW, so the model is 96.2 x 92.6 m with the centre moved 4.5 m NE and 3.3 m SE (SW hall 44.6 m, gap 11.6 m, NE hall 40.0 m, 80.2 m deep, back wing 12.4 m) |
| 40 | 230718900 | 53.574996, -113.529397 | 228 (SW, to 121 St) | 72.8 x 51.4 | high (the user; roundel, brick office and white block in photos 29-31). Measured 2026-11-03 on the 2017 and 2014 Wayback aerials: NW white flat-roofed block 29.0 x 36.7, brick office 12.7 wide, SE blue-roofed gabled hall 31.0 x 51.4 whose SW gable end (with the "40") stands 14.7 m forward of the office; all share the NE (airside) face |

Old generic placements removed from the generator (`SKIP`): "Hangar 11", "Hangar 14", "USAAF hangar T1" (1944-photo box about 40 m north of Hangar 7) and
"USAAF hangar T2" (a box on Hangar 8's spot). The three USAAF boxes land on the 2014 buildings that became Hangars 7, 8 and 11.

## Reasoning notes
- **East line numbering.** From north to south the line is 4, 5, 6, 7 (Hangar 7 is directly NW of the NAIT parkade, as in the "RCMP hangar" photo), then 8, then 11. Between 7 and 8 (and between 8 and 11) there is only pavement and car parking in 2014, so **Hangars 9 and 10 are not on this line** and were not found.
- **West group on 121 St** (settled by the user, 2026-10-21): Hangar 38 is the olive-mustard gabled hall at the SW (OSM 230718902); Hangar 39 is the pale-blue double hall in the middle (OSM 230718901); Hangar 40 is the white building at the NW end of OSM 230718900. The fire address (12009 121 St NW) sits beside the NW building.
- **Door and gable directions** are from the photos where visible: Hangar 11's arched end faces north (its shadow is arch-shaped), Hangar 14's door bays face south, 18 and 38/39 face their apron (SE / NE). For 5, 6, 7, 8 the sliding-door end is assumed to face west (the apron), except Hangar 8 (north); for 4 it is the west wall. Check in the sim against the photos.
- **Hangar 6 colours**: white gable ends and green long sides; the roundel is on the east end.
- Door counts, leaf widths and window grids are estimates from photos. Lettering that is not a texture (see `make_signs.py`) is only suggested with bars.

## What each model contains
See the docstrings in `hangars.py` / `gen_buildings.py` and the "What is built" list in `STATUS.md`; the models have been reworked many times against the photos, so a summary here would go stale.
