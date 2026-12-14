# Y77 Highway 16 / Sherwood Drive — modeling brief

Sherwood Drive crosses over Highway 16 (Yellowhead Trail, the Yellowhead Highway) on one structure, Alberta file 76647-1. Centre used by the project: 53.5703, -113.2954. It entered service in 2016 (Alberta export, status date 31 October 2016). It was built with the northeast Anthony Henday Drive, which opened to traffic on 1 October 2016 (Tromposch, Lewis and MacLaggan, IABSE 2017, abstract on Structurae; the abstract does not name Sherwood Drive). A Sherwood Park dealer's blog of 1 June 2016 already calls it "the new Sherwood Drive Interchange" and sends Broadmoor detours over it.

Sherwood Drive runs north and south. Southbound is the west carriageway and northbound the east one. A shared-use path (Trans Canada Trail) runs on the east side. Highway 16 runs east and west beneath: westbound is the north carriageway, eastbound the south one. South of the bridge the road is Sherwood Drive, in Strathcona County. North of it, OpenStreetMap names it 33 Street NE; the road ways change name at the Edmonton city limit, which OpenStreetMap draws through the north ends of the deck ways (53.570636). Alberta describes the structure as "IN EDMONTON" and lists its municipality as Strathcona County (CT STRATHCONA). Both are given.

The interchange is a diamond with two loops. The ramp terminals are at 53.5692 (south) and 53.5715 (north), on grade-level roads. No ramp passes under the deck.

This is not:

- Y76 Yellowhead at Broadmoor (53.570, -113.333), 2.4 km west. Broadmoor Boulevard there is also signed Sherwood Drive in places. Nothing is taken from Y76's structures (files 76339, 76648, 76649).
- Y78 Yellowhead / Clover Bar Road (53.570, -113.271), 1.6 km east (file 76646, 1968).
- 76647-2, a PROPOSED structure in the same file (see Bridge). It was never built.
- The 2016 sign gantries in files 76646, 76647 and 76648. Several are labelled "SHERWOOD DRIVE OVER YHT" in the export but are sign structures 0.2 to 2.0 km away.

Numbers below are cited. Where two sources disagree, both are given. Nothing was filled in by adding one figure to another. OpenStreetMap `maxheight` and lane tags are mapper tags. No OpenStreetMap width tag is set on any deck.

## Bridge

From the Alberta export, read 2026-12-14.

- **Type.** Span type NU (UNIQUE_SPAN_TYPES). The export does not expand the code; the H50 and Y76 briefs read it as a precast concrete NU girder. Deck material PCONC. The weathering-steel flag is blank.
- **Spans.** NUMBER_OF_SPANS_PIPES 2. Spans 40.85 m and 40.85 m. Maximum span 40.85 m. The export does not say which end is span 1.
- **Total length.** Nominal bridge length 81.7 m. THEORETICAL_BRIDGE_LENGTH is blank.
- **Girder depth.** Not published.
- **Piers.** Two spans means one pier. Pier cap concrete, pier shaft concrete. Pier shaft type and the number of columns are blank. A Mapillary frame from 2023 (`street/mly-759914002142441.jpg`) shows the pier in the Highway 16 median: a cap on four round columns, as seen from the east. It also shows the north abutment as a light-coloured wall with a fill slope above it, and a tall railing along the deck edge. The column count is read from one photo and is not confirmed.
- **Abutments.** Foundation type blank.
- **Skew.** SKEW_DEGREES is blank. The mapped deck ways run north–south (lon constant to 0.00001°) and Highway 16 runs east–west, so the plan crossing is close to square. That is mapped geometry, not a published skew.
- **Clearance.** Theoretical vertical clearance under 5.9 m. Theoretical horizontal clearance under 5.9 m (the export does not say what the horizontal figure measures). No measured clearance. OpenStreetMap tags `maxheight=5.9` on Highway 16 westbound (61014623). The eastbound way under the bridge (376742881) has no maxheight tag. The two sources give the same 5.9 m.
- **Sidewalks.** LEFT_SIDEWALK_WIDTH and RIGHT_SIDEWALK_WIDTH are blank. OpenStreetMap maps the path 617217494 (Trans Canada Trail, cycleway, foot and bicycle designated, asphalt) on the east side, 8.9 m east of the northbound centreline. Its width is not published.
- **Widening or rehabilitation.** None recorded. Original 2016 structure. Earliest substructure and superstructure dates both 31 October 2016. Last inspected 2 October 2026. Condition rating 66.7, sufficiency rating 66.4.

**Plan lengths are not structural lengths.** The mapped deck ways are 91.4 m (southbound, two ways), 90.9 m (northbound, two ways) and 99.7 m (path). Alberta gives 81.7 m. Use the Alberta spans for the structure and OpenStreetMap for the plan position.

**76647-2.** A PROPOSED standard bridge in the same file: "PROVINCIAL HIGHWAY 16 OVER WATERCOURSE NEAR CLOVERBAR 5", on Highway 16 westbound (L1 km 4.962), over "LOCAL ROAD". Status date 1 January 2009, no build year, no spans. Its point is 13.0 m east of 76647-1's. It carries approach data for Highway 16 (approach roadway width 12.98 m, ACP on cement-stabilized base, 2007; WAADT 50,520 in 2025). No bridge carries Highway 16 here in OpenStreetMap or in the street photos. Do not model it.

**No removed structure.** File 76647 has no REMOVED row. No REMOVED structure in the export lies within 1 km. A 2014 Mapillary frame (rps333, 458841151866332, not saved) shows a construction zone with cones on Highway 16 near this point, but no published source says what stood here before 2016.

## Approaches

No source gives a gradient, an elevation change, or a point where any road meets grade. The OpenStreetMap ways are plan geometry only. The approach chains in `geometry.json` run 400 m from each deck end. The 400 m cut is a chosen distance, not a grade point.

**Sherwood Drive southbound, south.** 458706961 (two lanes, turn lanes left|through|through) runs 67.6 m to the south ramp terminal at 53.569206. There the eastbound off-ramp (1279517119, 458706966) and the cross-link 458706976 join. Then 458706959 and 195782907 south.

**Sherwood Drive northbound, south.** 341915348 (three lanes), 1279517114 (four lanes), 458706957 and 458706956 (two lanes) north to the deck. The eastbound on-ramps leave at 53.568813 (103574735, Lloydminster) and at the south terminal (458706970).

**33 Street NE northbound, north.** 237531993 (four lanes, left|left|through|through) runs 100.7 m to the north ramp terminal at 53.571542. The westbound off-ramp (103574738, then 458706979) arrives there. Then 287959173 and 458706958 north.

**33 Street NE southbound, north.** 32830976, 1279517117 (three lanes), 1279517116 and 287959172 (two lanes) south to the deck. The westbound on-ramp (458706985, then 458706989, signed Edmonton; Yellowhead Trail) leaves at the north terminal.

**Path.** North: 1203978422 (Trans Canada Trail, 94.9 m), then on north as 539936346. South: 1203978426, 1203978427, 1203978428 and 1203978429 (84.5 m together), then 1085727508.

The 2023 frame `mly-759914002142441.jpg` shows the north abutment as a wall with a fill slope above it, and `mly-2112422332428409.jpg`, taken under the deck, shows the same wall with a railing on top beside Highway 16 westbound. The wall heights and lengths are not published.

**Roads under the deck** (`cross_roads` in `geometry.json`, crossing points under `crossings`):

- Highway 16 westbound, 61014623. Two lanes, 100 km/h, `maxheight=5.9`. Under the north span. The Alberta export locates the structure over `16:18 L1 4.949`.
- Highway 16 eastbound, 376742881. Four lanes (the fourth merges left), 100 km/h. Under the south span. Alberta: `16:18 R1 5.031`.

## Deck

**Elevation.** No deck elevation above sea level, and no vertical datum, is published. DECK_HEIGHT and ELEVATION_LEVEL are blank. There is no river here.

**Height above the road underneath.** Not published. The 5.9 m figure is a clearance, not a deck height.

**Thickness.** Not published.

**Width.** Total clear roadway 27.9 m (export). CLEAR_ROADWAY_L1, CLEAR_ROADWAY_R1 and GROSS_DECK_WIDTH are blank. The export gives no separate width for each carriageway, the median or the path. Alberta records one structure for both directions ("SHERWOOD DRIVE (NBL & SBL) OVER HWY 16 (EBL & WBL)"). OpenStreetMap maps the southbound and northbound centrelines 17.4 m apart, with the path 8.9 m east of the northbound one. Those are mapped centreline spacings, not widths.

**Lanes.** OpenStreetMap: southbound 2 lanes on the north part of the deck and 3 on the south part (left|through|through); northbound 2 lanes on the south part and 4 on the north part (left|through|through|through). Each carriageway way is split where the lane count changes, at 53.570157 (southbound) and 53.570106 (northbound). Both splits are near the Highway 16 median (53.570167). They are lane-tag splits, not documented joints. Speed 60 km/h (no maxspeed tag on 1279517115). Lane widths are not published. The export gives no lane count.

**Sidewalk or path.** The shared path on the east side (see Bridge). None mapped on the west side.

**Crossfall and longitudinal grade.** Not published. STRUCTURE_GRADE_PERCENT is blank.

## Which Alberta structure is Y77, and why

76647-1 is the only in-service bridge in the export or the structures layer within 1 km of the centre. Its location text names Sherwood Drive over both Highway 16 carriageways. Its export point (53.569901, -113.295432) is 3.7 m from the southbound deck way 1279517118, between the two carriageways, and 12.6 m south of the eastbound Highway 16 centreline. It is 26.8 to 28.7 m from the north deck ways. The layer point is 1.3 m from the export point. All five OpenStreetMap deck ways (103574817, 1279517118, 1279517115, 237531994 and path 617217494) are assigned to it.

No BIM inspection PDF is published (HTTP 404 for 76647-1, 76647-01, 76647 and 76647-2).

## Still missing

- Deck elevation above sea level and its datum. Soffit elevation. Height from the deck to Highway 16.
- Girder depth, girder count and deck thickness. Confirmation of what NU means.
- Skew (blank in the export).
- Which end is span 1. The pier position along the deck (the median is the likely place, but no source says so).
- Number of columns (four, seen in one photo, unconfirmed), column diameter, pier-cap shape and height. Abutment type, and the height and length of the abutment walls.
- Gross deck width; barrier, shoulder, median and lane widths inside the 27.9 m clear roadway; the path width.
- Crossfall and longitudinal grade.
- Where Sherwood Drive and 33 Street NE meet grade, and the gradient of each approach.
- What stood at this crossing before 2016.
- An openly licensed photograph of the structure. None was found. The Mapillary frames in `street/` are the only views.
