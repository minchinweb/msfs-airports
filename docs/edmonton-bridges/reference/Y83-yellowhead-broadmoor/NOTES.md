# Y83 Yellowhead at Broadmoor — modeling brief

Edmonton's east boundary, where Highway 16 (Yellowhead Trail, the Yellowhead Highway) meets Broadmoor Boulevard and 17 Street NE. Centre used by the project: 53.570, -113.333. The decks run from about -113.3366 to -113.3194. The Alberta export lists the structures in the City of Edmonton by location and in Strathcona County as municipality.

All seven structures entered service in 2016, when the 1969 interchange was rebuilt with the northeast Anthony Henday Drive (Alberta export, status date 31 October 2016). The northeast Henday opened to traffic on 1 October 2016 (Tromposch, Lewis and MacLaggan, IABSE 2017, abstract).

Highway 16 runs east and west. Eastbound is the south carriageway and westbound the north one. Between about -113.3343 and -113.3316 both carriageways ride on their own decks over the Highway 16 WS ramp and the rail tracks. Ramps to and from Broadmoor Boulevard fly over the WS ramp, the tracks and the Anthony Henday NE ramp. Broadmoor Boulevard runs north and south and crosses over Highway 16 at about -113.3198.

| Alberta file | ID | OSM way | What |
| --- | --- | --- | --- |
| 76339-4 | E | 61014754 | Highway 16 eastbound over the WS ramp and the CPR |
| 76339-5 | W | 61188097 | Highway 16 westbound over the WS ramp and the CPR |
| 76339-3 | SE | 103485468 and 445256282 | SE ramp (Henday southbound to Broadmoor and to Highway 16 east) over the WS ramp, the CPR and the AHD NE ramp |
| 76649-3 | ER1 | 377313189 | Highway 16 eastbound off-ramp to Broadmoor, over the WS ramp, the CPR (Willingdon) and the AHD NE ramp |
| 76649-4 | ER2 | 377313182 | The same off-ramp, over the AHD SE ramp |
| 76649-2 | WR | 274080406 | Broadmoor on-ramp to Highway 16 westbound, over the WS ramp |
| 76648-7 | — | 361933512, 1289752013, 318017032, path 666387567 | Broadmoor Boulevard northbound and southbound over Highway 16 eastbound and westbound |

This is not:

- H50 Henday / Yellowhead east (53.568, -113.345), the system interchange just west (Alberta files 76652, 76650, 78972). H50 holds ways 103485466, 1286222380, 103485470 and 32831646 (the WS ramp; H50 models it west of lon -113.3365), and the Yellowhead carriageways 444831505, 1286178499 and 61013981 west of -113.3365. They are recorded in `geometry.json` only as neighbours, or clipped at -113.3365. None of H50's spans or widths apply here.
- Y84 Highway 16 / Sherwood Drive (53.5703, -113.2954), about 2.5 km east of the centre.
- The 1969 structures of the same files: 76339-1 and 76339-2 (CPR overpasses on Highway 16, five spans each), 76648-1 (Broadmoor over Highway 16, two spans) and 76649-1 (Cloverbar structure 7, three spans). All four are REMOVED in the export. Do not model them.

Numbers below are cited. Where two sources disagree, both are given. Nothing was filled in by adding one figure to another. OpenStreetMap `maxheight` tags are mapper tags. No OpenStreetMap width tag is set on any deck.

## Bridge

All seven, from the Alberta export (read 2026-12-14). WG and NU are the export's span-type codes. The H50 brief reads them as welded steel girder and precast concrete NU girder; the export does not expand them.

| File | Type | Spans (m) | Nominal length (m) | Piers | Skew | Weathering steel |
| --- | --- | --- | --- | --- | --- | --- |
| 76339-4 E | WG | 32, 53, 39.075 | 124.075 | 2 | −52° | Y |
| 76339-5 W | WG | 32, 53, 39.85 | 124.85 | 2 | −52° | Y |
| 76339-3 SE | WG | 32, 46, 37, 45 | 160 | 3 | −44° | Y |
| 76649-3 ER1 | NU | 57.71, 54.31, 47 | 159.03 | 2 | −39° | blank |
| 76649-4 ER2 | NU | 51, 51 | 102 | 1 | blank | blank |
| 76649-2 WR | WG | 48.84 | 48.84 | none | 55° | Y |
| 76648-7 | NU | 44.85, 37.3, 36.85 | 119 | 2 | blank | Y |

The pier count is the span count less one. NUMBER_OF_SPANS_PIPES matches the span list in every row, and none has more than five spans, so the export's five span columns hold all of them. The export does not say which end is span 1. 76648-7 is NU and is also flagged weathering steel. Both are in the same row. They were not reconciled.

**Piers.** Concrete pier caps and concrete pier shafts on all six multi-span structures (export). WR has no pier material, and it has one span. The pier shaft type and the number of columns per pier are blank. Abutment foundation type is blank.

**Deck.** Concrete deck on all seven. Wearing surface "ACPHRM W PROTECTION BOARD" on all seven (export).

**Girder depth.** Not published for any of the seven.

**Clearance.** Theoretical vertical clearance under each structure (export). The theoretical horizontal figure is the same number in every row. The export does not say what the horizontal figure measures. No measured clearance is given.

| File | Vertical under (m) |
| --- | --- |
| 76339-4 E | 8.0 |
| 76339-5 W | 7.87 |
| 76339-3 SE | 7.35 |
| 76649-3 ER1 | 6.24 |
| 76649-4 ER2 | 6.02 |
| 76649-2 WR | 5.89 |
| 76648-7 | 6.15 |

OpenStreetMap tags `maxheight=5.9` on Highway 16 eastbound (61015228) and westbound (428834835), the ways under 76648-7. Alberta gives 6.15 m for that structure. Both are given. The 5.9 is a mapper tag.

**Sidewalks.** The export's left and right sidewalk widths are blank for all seven. OpenStreetMap maps a shared-use path (way 666387567, foot and bicycle designated, concrete, not segregated) on the Broadmoor Boulevard structure, east of the northbound lanes. Its width is not published.

**Widening or rehabilitation.** None recorded. All seven are original 2016 structures, last inspected 11 to 17 September 2026.

**Plan lengths are not structural lengths.** The mapped bridge ways are 126.9 m (E), 133.6 m (W), 176.0 m and 212.9 m (the two SE branches), 172.3 m (ER1), 121.1 m (ER2), 52.5 m (WR), and 121.6 m (Broadmoor southbound), 121.4 m (northbound, two ways) and 118.1 m (path). Use the Alberta spans for the structure. Use OpenStreetMap for the plan position.

## Approaches

No source gives a gradient, an elevation change, or a point where any road meets grade. The OpenStreetMap ways are plan geometry only. The ramp chains in `geometry.json` run from each deck to the next deck, to a Broadmoor ramp terminal, to a Highway 16 merge, or to the H50 boundary. Those end points are junctions, not grade points.

**Highway 16 eastbound, west.** Way 444831505, three lanes, from the H50 boundary at -113.3365 to the deck (147.3 m kept of 450.9 m). The ER1 off-ramp (377313186) leaves it at -113.3411, inside H50's area.

**Highway 16 eastbound, east.** Way 1289752011, three lanes, 317.1 m to the NE ramp merge at -113.3275, then 61015228 east under the Broadmoor structure. The SE ramp to Lloydminster (445256283) merges at -113.3195.

**Highway 16 westbound, east.** Way 428834835 from -113.3093, under the Broadmoor structure, to the deck. The WR chain (396254256) joins at the deck's east end, -113.3316.

**Highway 16 westbound, west.** Way 556776246, four lanes, 181.0 m from the deck to the H50 junction at -113.33638.

**SE ramp.** H50's 103485466 splits at -113.33658. The Broadmoor branch (103485465, one lane, then deck 103485468, then 103485467) runs to a junction at -113.3277 and on to the Broadmoor south terminal (376742882, 1286997347, 617217493). The Lloydminster branch (H50's 1286222380, then deck 445256282, then 445256283, two lanes) runs 908.4 m to the Highway 16 eastbound merge, under ER2 and the Broadmoor structure.

**ER1 and ER2.** Off-ramp 377313186 (two lanes, 414.0 m) climbs to ER1. Way 377313185 (76.5 m) joins ER1 to ER2. Whether it is on fill or at grade is not published. Way 442373897 (350.8 m) runs from ER2 to the junction at -113.3241. The export locates both structures on the same off-ramp, `16:18 C1-1OR`, at km 0.377 and km 0.635.

**WR.** From the Broadmoor north terminal (1280106475, then 367274653) over the WS ramp (274080406), then 396254256 (455.2 m) to Highway 16 westbound. A Mapillary frame from 2023 shows a tall MSE wall beside the WS ramp near the WR crossing (`street/mly-254804930974662.jpg`). The wall's height and length are not published.

**Broadmoor Boulevard.** Northbound: 344016481 (two lanes) from the south terminal, the deck, then 344016490 (three lanes) to the north terminal. Southbound: 458706948, the deck, then 32832391 (one lane tag each). Path: 666387568 to the north and 591130210 to the south, asphalt.

**Roads and tracks under the decks** (`cross_roads` in `geometry.json`, with crossing points under `crossings`):

- The WS ramp, 32831646. Two lanes, 80 km/h, 216 South. It starts at -113.3174 and passes under 76648-7, WR, W, E, ER1 and SE. H50 holds it.
- The AHD NE ramp, 376090555, under SE and ER1.
- The Lloydminster continuation of the SE ramp, 445256283, under ER2 and 76648-7.
- Highway 16 eastbound (61015228), westbound (428834835) and the westbound off-ramp to Broadmoor (32834820), under 76648-7.
- Three tracks under E, W, ER1 and SE: 1308985572, named Scotford Subdivision and operated by Canadian Pacific Kansas City in OpenStreetMap; 38069885, CPKC, tagged yard; and 38069884, tagged branch with no operator. Alberta calls the railway "CPR" and, for ER1, "CPR (Willingdon)". Both names are given.

## Deck

**Elevation.** No deck elevation above sea level, and no vertical datum, is published for any of the seven. The export's DECK_HEIGHT field is blank for all seven. There is no river here, so gauge 05DF001 does not apply.

**Height above the road or track underneath.** Not published. The clearances under Bridge are clearances, not deck heights.

**Thickness.** Not published.

**Width.** Total clear roadway (export): E 17.1 m, W 20.8 m, SE 17.325 m, ER1 12.4 m, ER2 12.4 m, WR 10.3 m, 76648-7 24.2 m. Gross deck width is blank for all seven. Barrier and shoulder widths are not published.

76648-7 carries both directions of Broadmoor Boulevard in one structure ("BROADMOOR BLVD (NBL & SBL) OVER HWY 16 (EBL & WBL)"). OpenStreetMap maps it as a southbound way and a northbound way about 14 m apart, with the path about 9 m east of the northbound way. The export gives no separate width for each carriageway.

**Lanes.** OpenStreetMap: three lanes on the eastbound deck. No lanes tag on the westbound deck, which feeds the four-lane 556776246. The SE deck has one lane on the Broadmoor branch and two on the Lloydminster branch. ER1, ER2 and WR have no lanes tag. On Broadmoor, the northbound north part has three lanes; the other two ways have no tag. Highway 16 is tagged 100 km/h, Broadmoor 60 km/h. The export gives no lane count. Lane widths are not published.

**Sidewalk or path.** The shared path on the east side of 76648-7 (see Bridge). None on the other six.

**Crossfall and longitudinal grade.** Not published. The export's structure grade field is blank for all seven.

## Which Alberta structures are Y83, and why

The seven 2016 major bridges of files 76339, 76649 and 76648 are the only in-service major bridges in the structures layer between -113.340 and -113.305. The nearest others are H50's 76652 and 76650, west of -113.343. All seven layer points are within 1.3 m of the export coordinates.

- 76339-4 and 76339-5 are on Highway 16 (`16:18 R1 2.447` and `16:18 L1 2.396`; R1 is eastbound, L1 westbound). Both are over `RAMP 88-3 A` and the CPR. Their export points lie 11.6 m and 22.2 m beyond the west ends of the mapped decks 61014754 and 61188097.
- 76339-3 is over the WS ramp, the CPR and the AHD NE ramp. Only the outline 1494403353 crosses all three there, and it contains both 103485468 and 445256282. The export point is 2.8 m and 8.8 m from the two ways. The export's LOCATED_ON lists two ramps (`RAMP 93-3 B, RAMP 88-3 J`), which matches two branches on one structure.
- 76649-3 and 76649-4 are both on the off-ramp `16:18 C1-1OR`. 377313189 crosses the WS ramp, the tracks and 376090555; 377313182 crosses 445256283. The export points are 8.7 m and 10.6 m from the ways.
- 76649-2 is on `RAMP 88-3 F` over `RAMP 88-3 A`. 274080406 is the only deck over the WS ramp near -113.3240. The point is on the way (0.0 m).
- 76648-7 is Broadmoor Boulevard over Highway 16 at `16:18 L1 3.337` and `R1 3.418`. The point is 3.5 m from 361933512.

No BIM inspection PDF is published for any of the seven (HTTP 404). The same files also hold 2016 sign structures. They are listed in the export and the layer, and noted in `geometry.json`.

## Still missing

- Deck elevation above sea level and its datum, for all seven. Soffit elevations.
- Height from each deck to the road or track underneath.
- Girder depth and deck thickness, for all seven. Confirmation of what WG and NU mean, and why 76648-7 is both NU and weathering steel.
- Which end is span 1 on each structure. Pier positions along each deck.
- Number of columns per pier, pier type and height, pier-cap shape, abutment type.
- Gross deck width, and barrier, shoulder and lane widths inside each clear roadway. The width of each Broadmoor carriageway and of the path.
- Crossfall and longitudinal grade on every deck.
- Where each ramp and carriageway meets grade. Gradient and elevation change of every approach. Height and length of the MSE walls.
- Lane counts on the westbound deck, ER1, ER2, WR and Broadmoor southbound.
- Why the E and W export points sit 12 to 22 m west of the mapped deck ends.
- An openly licensed photograph of any of the seven structures. None was found. The Mapillary frames are dashcam views from the WS ramp underneath.
