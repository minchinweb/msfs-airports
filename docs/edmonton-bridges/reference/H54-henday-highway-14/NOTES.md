# H54 Highway 14 / Henday — modeling brief

The Bretona Interchange is the 2007 system interchange where Anthony Henday Drive (Highway 216, southeast leg) meets Highway 14 (Poundmaker Trail, towards Cooking Lake, Camrose and Wainwright). Alberta files its five bridges as 85071-1 to 85071-5, structure name "Bretona Interchange", all in service since 25 September 2007 (Alberta export). The southeast Henday opened in October 2007 (Wikipedia, Anthony Henday Drive, citing Alberta Transportation's 25 January 2005 release; Gauer, TAC 2008). Wikipedia lists it as exit 67, "Bretona Interchange", a semi-directional T interchange and the south end of the Highway 14 concurrency. Centre used by the project: 53.449, -113.336.

Directions of travel:

- The Henday runs roughly north and south here. 85071-1 carries the northbound lanes and 85071-2 the southbound lanes. They are twin decks at about 53.4565, -113.344.
- The Highway 14 S-E ramp (OSM 37662474; Alberta's Highway 14 R1) leaves the Henday southbound at 53.4672, near Whitemud Drive. It runs south-east beside the CN Camrose Subdivision, under 85071-1 and -2, then under 85071-3 and -4, and joins Highway 14 east.
- 85071-3 and -4 are the two layer-2 connector decks side by side at 53.449, -113.336. 85071-3 carries the Henday northbound connector to Highway 14 east (eastbound). 85071-4 carries Highway 14 westbound to 216 West (westbound).
- 85071-5 is the same westbound connector, 530 m further west, crossing both Henday carriageways at 53.4507, -113.346.

This is not:

- H53, Henday / Whitemud Drive east (53.4829, -113.3427), 3.7 km north, or Alberta 81157-2 (Whitemud Drive over Highway 216, 1997).
- W343, Whitemud / 17 Street flyover (53.482, -113.364).
- L113, Highway 14 / Highway 21 (53.4468, -113.2461), 6 km east.
- Alberta 85072-1, 34 Avenue over the Henday (53.4652, -113.3448), 1.5 km north.
- The Mill Creek and Fulton Creek culverts 85120-1, 08211-1, 00882-1 and 00880-1. 85120-1 sits under the CN line inside the interchange (see "Rail"). None is a bridge to model.
- The sign trusses 85071-6 to -12. They share the file number. 85071-7 and -12 are listed in `geometry.json` for reference only.

Numbers below are cited. Where two sources disagree, both are given. Nothing was filled in by adding one figure to another.

## Bridges

From the Alberta export (read 2026-12-14), the Alberta inspection forms of February 2013, and Gauer (2008). The form named `85071-1.pdf` actually holds structure 3 (85071 E1-3), and `85071-2.pdf` holds structure 5 (85071 W2-5). No form was found for structures 1, 2 or 4.

All five decks have the same basic description:

- Span type WG. The export does not expand WG.
- WEATHERING_STEEL is Y. The 2013 forms rate the girder flanges, webs, stiffeners, splices, welds and cross frames, and say "Weathering steel".
- Deck material precast concrete (PCONC).
- Wearing surface "ACP;POUR IN PLACE;HOT". The 2013 forms give ACP, 80 mm thick.
- Load rating CL800 (2013 forms). Single 28 t, semi 49 t, train 62 t.
- Every clearance field, DECK_HEIGHT, ELEVATION_LEVEL, STRUCTURE_GRADE_PERCENT and THEORETICAL_BRIDGE_LENGTH is blank.
- No rehabilitation or widening is recorded. Last inspected 11 April 2025.

Gauer (2008) describes the design of 85071-1 to -4. Those structures had different numbers in the design (9.1/9.2 and 8.2/8.3). He also notes that many southeast Henday bridges have MSE-wall abutments with precast concrete facing panels, and that voids were left for future widening. The Mapillary frames in `street/` show block-faced walls at the abutments of 85071-1 to -4, and panel-faced walls at 85071-5.

### 85071-1 (N1) and 85071-2 (S1): Henday over the Highway 14 S-E ramp and the CNR

- **Spans.** Two spans each. 85071-1 has spans of 35.76 and 66.554 m (nominal length 102.314 m). 85071-2 has spans of 37.008 and 67.644 m (nominal 104.652 m). Gauer (2008) says twin 53° skewed two-span structures, with spans of 37.0 and 67.0 m, "investigated at the beginning of detail design". Both sets of figures are given.
- **Skew.** The export gives -40° for both. Gauer gives 53°. Both are given.
- **Girders.** Steel, with "a haunched section" that "reduced the girder depth over the CNR span and provided for the CNR vertical clearance". There are "massive concrete diaphragms" at the abutments to avoid bearing uplift (Gauer). Girder depth is not published.
- **Pier.** One pier each. Gauer: "a pier was placed between the CNR and Hwy 216 SB instead of the fill material." Concrete cap and shaft (export). PIER_SHAFT_TYPE is blank.
  - The frame `street/mly-381262856530634.jpg` (2019) shows the southbound deck from the S-E ramp. Under the deck there are round columns under a cap, between the ramp and the railway.
  - The number of columns is not published.
- **Which span crosses what.** The export does not say. On the mapped ways, the rail crosses 23426533 20 m from its south end and the ramp crosses it 86 m from that end. On 23426537 the ramp is 32 m from its north end and the rail 99 m from that end. That fits Gauer's pier between the railway and the ramp, with the short span over the railway, but no source states it.
- **Abutments.** Pile foundation, concrete (export).
- **Width.** Clear roadway 12.9 m. Gross deck width 13.9 m.
- **Clearance.** Not published. The original proposal had "a clear opening of 11.0 m at the railway" (Gauer). That was a single-span scheme that was not built.
- **Condition.** Condition 55.6 (both). Sufficiency 46.0 (N1) and 44.4 (S1). Estimated replacement 2059.

### 85071-3 (E1) and 85071-4 (W1): Highway 14 connectors over the S-E ramp and the CNR

- **Spans.** Three spans each: 30.4, 40.6 and 50.484 m. Nominal length 121.484 m. The 2013 form for -3 gives the same: "WG, 3 Spans, Lengths(m): 30.4-40.6-50.484".
- **Design history.** Gauer (2008): the first scheme was separate spans over the CNR and over "Hwy14 SBL", with an MSE wall "island" between them. That scheme was changed to "a 3-span continuous structure with the middle span replacing the MSE 'island'". The gradeline was unchanged. "A haunched section reduced the girder depth over the CNR span." He also mentions "variable depth sections" and a "high skew". The skew is blank in the export.
- **Which span crosses what.** The export does not say. On the mapped ways the railway is at the west end: 20 m from the west end of 23426711, and 27 m from the west end of 23426717 (117 m from its east end). The ramp is at the east end: 32 m from the east end of 23426711 and 34 m from the east end of 23426717. No source says whether the 50.484 m span is at the ramp or the railway end.
- **Piers.** Two piers each. Concrete cap and shaft. PIER_SHAFT_TYPE is CIRCLE (export). The 2013 form for -3 gives PIER-COLUMN, "Total Number of Bearing Piles : 4:4", coated cream, and "Clear zone of > 9m to columns". The column count per pier is not published. The frame `street/mly-389992552203126.jpg` (2019) shows several round columns under a cap.
- **Bearings.** Pot bearings, expansion and fixed (2013 form, -3).
- **Abutments.** ABUTMENT_FOUND fields are blank for both. Gauer: MSE walls retain the approach fills.
- **Width.** Clear roadway 12.9 m. Gross deck width 13.9 m.
- **Clearance.** Not published in the export. The 2013 form for -3 says clearance is posted, "Lane EB On Bridge (m) 5.9", with the remark "Posted on bridge to North". That is a posting, not a measured clearance.
- **Condition.** Condition 50.0 (both). Sufficiency 47.2 (E1) and 48.7 (W1). Estimated replacement 2050.

### 85071-5 (W2): the westbound connector over the Henday

- **Spans.** Two spans: 62.812 and 52.61 m. Nominal length 115.422 m. The 2013 form gives "WG, 2 Spans, Lengths(m): 62.812-52.61".
- Gauer (2008) does not describe it.
- **Pier.** One pier. The 2013 form gives PIER-SOLID, "Total Number of Bearing Piles : 0", coated cream. The shaft is concrete. The cap material and shaft type are blank in the export.
  - `street/mly-763593355640936.jpg` (2023) shows one round column under the deck, on the median side of the southbound carriageway.
  - On the mapped ways, the northbound carriageway crosses 35 m from the deck's east end and the southbound 90 m from that end.
- **Abutments.** Pile foundation (export). The 2013 form lists concrete bearing seats and gravel slope protection. `street/mly-500056678012366.jpg` (2018) shows the east abutment and a panel-faced wall.
- **Bearings.** Pot bearings (2013 form).
- **Skew.** Blank. The form says "On curve" and lists "Delinators for curve".
- **Width.** Clear roadway 13.9 m. Gross deck width 14.9 m.
- **Clearance.** Posted 5.8 m northbound and 6.3 m southbound (2013 form). OSM tags maxheight 5.8 on 611335407 and 6.3 on 984139012, the Henday ways under it. Those are mapper tags with the same numbers as the posting. They are postings, not measured clearances.
- **Condition.** Condition 61.1. Sufficiency 53.8. Estimated replacement 2049.

### Rail

There is no open railway bridge at H54. The CN Camrose Subdivision passes under 85071-1, -2, -3 and -4.

- **929522007** (bridge=yes, layer 1, 41.0 m, 53.4509 to 53.4512, -113.3384 to -113.3388) crosses no mapped way. Alberta 85120-1, "Mill Creek culvert located under CNR", lies under it: one 2.4 m round concrete jacking pipe, 34.3 m long, built in 2007. The 2013 form for 85120-1 gives 3.3 m of cover. Gauer (2008) calls it Structure 8.4 and says it was jacked, augered and tunnelled under live traffic. Model the track on fill here. The culvert is context only.
- **1537626189** and **1537626191** (bridge=yes, layer 0, 20.8 and 21.4 m, near 53.4559 and 53.4563, -113.344) cross nothing. They lie under the Henday decks 23426533 and 23426537. The rail on either side (1537626188, 1537626190) is layer 1. These are the track passing under 85071-1 and -2, not rail bridges. No structure is recorded at either point.

## Approaches

No source gives an approach gradient, an elevation change, or the point where any road meets grade. The OpenStreetMap ways are plan geometry only. In `geometry.json` the approach chains are kept to the first node at or past 400 m from each deck end, except for two sparse Henday ways that are kept whole. The 400 m cut is a chosen distance, not a grade point.

The 2013 form for 85071-3 gives the approach vertical alignment as "Typical grade separation crest curve". It gives the horizontal alignment as "Curve to East & West". The approach roadway is 14.2 m wide, "Approaches settled, East patched", with 99 m of guardrail ending in Fleat terminals. The form for -5 gives an approach roadway width of 14.4 m and 99 m of guardrail. Neither form gives a grade.

**85071-1 (Henday northbound).**
- South: 611335407. It passes under 85071-5 about 550 m south of the deck. The connector 23224986 to Highway 14 east leaves it at node 246293698, 1.35 km south.
- North: 251254660, towards 34 Avenue.

**85071-2 (Henday southbound).**
- North: 251254663. It starts where the S-E ramp 37662474 leaves, 1.1 km north.
- South: 984139012. It passes under 85071-5, and the westbound connector 23426749 joins it.

**85071-3 (eastbound connector).**
- West: 23224986 from the Henday northbound.
- East: 23426712. It meets the S-E ramp at node 773437511, 1.5 km east, where Highway 14 east begins.

**85071-4 (westbound connector).**
- East: 23224984 from Poundmaker Trail, which leaves Highway 14 at node 773422341, 680 m east.
- West: 23426716 (533.5 m) to 85071-5.

**85071-5.**
- East: 23426716, the same link from 85071-4.
- West: 23426749. It joins the Henday southbound at node 1315178899, 1.1 km south-west.
- No source says whether 23426716 comes down to grade between 85071-4 and -5. The OSM way has no bridge tag.

Gauer (2008) gives the reason for the low profile at 85071-3 and -4: the configuration "was driven by the need to lower the profile to reduce the fill quantity". The approach fills are retained by MSE walls at each abutment.

**Roads and rail under the decks** (`cross_roads`, crossing points under `crossings`):

- Highway 14 S-E ramp 37662474. Two lanes, 90 km/h. Under 85071-1, -2, -3 and -4.
- CN Camrose Subdivision: 1537626189 under -1, 1537626191 under -2, and 618114721 under -3 and -4. The line is tagged 40 mph, standard gauge and not electrified.
- Henday northbound 611335407 and southbound 984139012 under -5. Two lanes each, 100 km/h.

## Deck

**Elevation.** No deck elevation above sea level, and no vertical datum, is published for any of the five decks. DECK_HEIGHT and ELEVATION_LEVEL are blank.

**Height above the road or rail underneath.** Not published. The posted clearances (5.9 m under -3; 5.8 and 6.3 m under -5) are postings. No measured or theoretical clearance is in the export for structures 1 to 5. Gauer says the haunched girders "provided for the CNR vertical clearance", but gives no number.

**Thickness.** Not published. The wearing surface is 80 mm of asphalt (2013 forms, -3 and -5).

**Width.**
- 85071-1 to -4: clear roadway 12.9 m and gross deck width 13.9 m.
- 85071-5: clear roadway 13.9 m and gross deck width 14.9 m.
- CLEAR_ROADWAY_L1 and R1 are blank.
- On the mapped ways, the two Henday deck centrelines are 37 to 39 m apart, and the two connector deck centrelines 30.2 to 30.4 m apart. Those are mapped centreline spacings, not widths or gaps.

**Lanes.** Two lanes on each deck (OSM). Speed limits: 100 km/h on the Henday decks and 90 km/h on the connectors (mapper tags). Lane and shoulder widths are not published.

**Barriers.** "SINGLE SLOPE CONCRETE BARRIER" curbs. There is no separate bridge rail ("X") and no sidewalk (2013 forms, -3 and -5). The Mapillary frames show plain concrete parapets with a fence on top of the abutment walls.

**Drainage and joints.** "No drains" on -3. Gland expansion joints at both abutments: -3 has gaps of 65 mm (west) and 100 mm (east); -5 has 115 mm (west) and 110 mm (east).

**Crossfall and longitudinal grade.** Not published. The decks of -3 and -5 are on horizontal curves (2013 forms). The approach to -3 is a crest curve.

**Sidewalk or path.** None. No path or cycleway passes over or under any H54 deck in OSM.

## Which Alberta structures are H54, and why

Each export point is 0.5 to 2.2 m from one OSM deck way. The Alberta structures layer gives a point within 1.3 m of each export point.

| Alberta | VI | Located on | Located over | OSM way | Distance |
| --- | --- | --- | --- | --- | --- |
| 85071-1 | N1 | 216 L1 km 12.827 | 14 R1 km 0.780 | 23426533 | 0.5 m |
| 85071-2 | S1 | 216 R1 km 12.787 | 14 R1 km 0.710 | 23426537 | 0.5 m |
| 85071-3 | E1 | 14 R2 km 1.097 | 14 R1 km 1.805 | 23426711 | 1.1 m |
| 85071-4 | W1 | 14 L2 km 1.454 | 14 R1 km 1.762 | 23426717 | 1.5 m |
| 85071-5 | W2 | 14 L2 km 0.778 | 216 R1 km 13.493, L1 13.491 | 23426756 | 2.2 m |

The second-nearest deck way is at least 28.6 m away in each case (`geometry.json`). The visual identifiers agree with the mapped directions: N1 is the northbound way, S1 the southbound way, E1 the connector to 14 East, and W1 and W2 the connector to 216 West.

## Still missing

- Deck elevations above sea level and their datum, for all five decks. Soffit elevations. Measured clearances over the ramp, the railway and the Henday.
- Girder depth at the piers and at midspan for every deck. The depth of the haunch. The number of girders.
- What WG stands for in Alberta's span-type codes.
- Which span of 85071-1 to -4 crosses the railway and which the ramp (the mapped positions suggest an answer; no source states it). Pier positions along each deck.
- The column count and diameter of each pier, and the cap shape. The shape of the 85071-5 "PIER-SOLID" pier, beyond the single round column seen in one Mapillary frame.
- The skew of 85071-3, -4 and -5 (blank). Which skew is right for -1 and -2: -40° (export) or 53° (Gauer).
- Abutment and MSE wall heights. Wall facing type for each abutment.
- Barrier height, shoulder widths and lane widths inside the 12.9 m and 13.9 m clear roadways. Crossfall. Longitudinal grades and vertical curve lengths.
- Where each approach meets grade, and whether the link 23426716 between 85071-4 and -5 comes down to grade.
- An inspection form for 85071-1, -2 and -4.
- An openly licensed photograph of the bridges. The only one found (`photos/`) shows a deck at the edge of the frame, about 700 m away. The Mapillary frames in `street/` are the best views, with an unconfirmed licence.
