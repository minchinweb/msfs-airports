# L113 Highway 14 / Highway 21 — modeling brief

Highway 21 crosses over Highway 14 (Poundmaker Trail) on one deck, carrying both directions. Alberta files it as 77126-1, in service 1972 (Alberta export, status date 1 January 1972). Alberta's location text is "HIGHWAY 21 OVER HIGHWAY 14 INTERCHANGE, 10 KM SE OF SHERWOOD PARK". Structure name EDMONTON. Municipality Strathcona County. Centre used by the project: 53.4468, -113.2461.

Highway 21 runs north and south on the deck: northbound on the east half, southbound on the west half. Highway 14 runs east and west beneath, as two divided carriageways. Two loop ramps of the interchange also pass under the deck: the Highway 21 southbound to Highway 14 East loop along the south side of Highway 14 eastbound, and the Highway 21 northbound to Highway 14 West loop along the north side of Highway 14 westbound.

**One deck, not two.** Alberta has a single structure, located on both Highway 21 roadways ("21:26 R1 24.664, 21:26 L1 24.665"). Its total clear roadway is 20.1 m and its gross deck width 23.5 m. The 2013 inspection form counts 28 girders for the structure and says "4 lane over bridge then 2 lane both directions". OpenStreetMap draws two one-way ways (32834350 northbound, 32834764 southbound) 8.9 m apart, inside one `man_made=bridge` outline (1575181297). The Mapillary frames in `street/` show one continuous fascia and one rail along it.

This is not:

- H54 Highway 14 / Henday (53.449, -113.336), 6 km west.
- Y79 Bremner Cloverleaf, Highway 16 / Highway 21 (53.5702, -113.2461), 13 km north.
- The other rows of file 77126. 77126-2 (sign truss, REMOVED) and 77126-3 (sign truss, 1994, REMOVED 2007) are gone. 77126-4 is a 2007 "TUBE STRUCTURE", a sign structure on a pile footing, 315 m north of the deck. Not modelled here.

Numbers below are cited. Where two sources disagree, both are given. Nothing was filled in by adding one figure to another. OpenStreetMap `maxheight` and lane tags are mapper tags.

## Bridge

From the Alberta export (read 2026-12-14) and the Alberta inspection form of 4 January 2013.

- **Type.** Span type FC (UNIQUE_SPAN_TYPES). The 2013 form gives the primary span as "FC, 2 Spans". The export does not expand FC. Alberta's 2023 Class A inspection course lists FC with FM, LF and VF under "Prestressed Concrete Girder Rating", with chamfer cracks among the typical defects. The 2013 form reports "FC chamfer cracks in most girders extending into deck U/S". The Canadian Journal of Civil Engineering paper "Performance assessment of FC girder bridges in Alberta" describes FC bridges as precast prestressed concrete multi-girder bridges with shear key joints (abstract only). Deck material "Precast CONCRETE". The weathering-steel flag is blank.
- **Spans.** NUMBER_OF_SPANS_PIPES 2. Spans 36.6 and 36.6 m. Maximum span 36.6 m. The 2013 form gives the same: "36.6-36.6".
- **Total length.** Nominal bridge length 73.2 m. THEORETICAL_BRIDGE_LENGTH is blank.
- **Girders.** "Number Of Girders : 28" on the 2013 form, for the structure; the form does not split it by span. Special features "EXT LATER POST TENS" (external lateral post-tensioning) and "UNDERSLUNG DIAPHR" (underslung diaphragms). Girder depth is not published. No source gives the FC section shape.
- **Piers.** Two spans means one pier. Pier type PIER-SOLID (2013 form). Pier cap and shaft concrete (export). PIER_SHAFT_TYPE is blank. Pier coating grey. The form mentions a "keeper block west end of pier cap" and "2 medium cracks at base". The Mapillary frames `street/mly-1234794966979613.jpg` and `street/mly-1081413382893533.jpg` show a single grey pier in the Highway 14 median, a wall that flares outward toward the top under the deck. Its dimensions are not published, and the photos were not scaled.
- **Abutments.** Pile foundation, steel piles (export). Concrete bearing seats. Concrete slope protection on the headslopes (2013 form), visible under both ends in the Mapillary frames. Reinforced pad bearings, fixed at the abutments.
- **Skew.** SKEW_DEGREES is blank. The 2013 form gives "Clear Roadway/Skew 20.1 /" with the skew blank. The mapped deck ways run north–south (longitude constant to 0.00001°) and Highway 14 east–west, so the plan crossing is close to square. That is mapped geometry, not a published skew.
- **Clearance.** Theoretical vertical clearance under 5.5 m. Measured vertical clearance under 5.42 m. Theoretical horizontal clearance under 5.5 m (the export does not say what the horizontal figure measures). The 2013 form gives a required posting of 5.3 m on both Highway 14 roadways, posted signs of 5.4 m (eastbound) and 5.3 m (westbound), and "VCM minimum 5.58 m in E/B lanes" and "VCM minimum 5.48 m in W/B lanes". OpenStreetMap tags both Highway 14 ways `maxheight=5.4`. The 2019 frame `street/mly-1234794966979613.jpg` shows a 5.4 m sign on the west fascia over the eastbound lanes.
- **Bridge rail.** "GALVANIZED STEEL BRIDGE TUBE" on galvanized steel posts, painted, standard curbs (2013 form). The Mapillary frames show a tube rail on posts along the top of each fascia.
- **Sidewalks.** None. LEFT_SIDEWALK_WIDTH and RIGHT_SIDEWALK_WIDTH are blank; the form marks the sidewalk item X (not present).
- **Widening and rehabilitation.** The export has no rehabilitation field. Earliest substructure and superstructure dates are both 1 January 1972. The 2013 form mentions an FRC deck overlay that seals the weep tubes. Later events:
  - 4 July 2025: a truck hauling a grain silo struck "the bottom section of a bridge" on Highway 21 at Highway 14. RCMP reported "significant damage"; the bridge was to stay closed until assessed (Global News).
  - Strathcona County (page modified 18 June 2026) lists for the Highway 21 overpass over Highway 14: "Rehabilitation of centre concrete median" and "Bridge repairs including resurfacing the bridge and approaches", May to November 2026, "with potential to carry over to 2027".
  - Neither describes a change to the spans, the width or the silhouette. Model the 1972 form.
- **Condition.** Last inspected 7 March 2025 (before the July 2025 strike). Condition rating 38.9. Sufficiency 45.5. Estimated replacement year 2031; "Est Rem Life < 5 yrs". The 2013 form gave 2040. No replacement project was found.

**Plan lengths are not structural lengths.** Each mapped deck way is 86.9 m, and the outline is about 87.1 by 23.0 m. Alberta gives 73.2 m nominal and 23.5 m gross deck width. Use the Alberta spans for the structure and OpenStreetMap for the plan position.

**Location.** The export point (53.446234, -113.246114) and the structures-layer point (1.3 m from it) lie about 17 m south of the mapped south edge of the deck. No other structure is there. Both deck ways are assigned to 77126-1.

## Approaches

No source gives a gradient, the elevation change or the point where any road meets grade. The 2013 form gives the vertical alignment of the approach road only as "Crest curve" and the horizontal as "On/off ramps. Typical of overpass." The approach chains in `geometry.json` run 400 m from each deck end. The 400 m cut is a chosen distance, not a grade point.

**Highway 21 northbound, south.** 1383376016 (two lanes, 146.5 m) from the deck to node 1855952986, then 1383376014 (two lanes, 97.8 m), then 32834776 (`lanes=1`) toward 53.4397. The 2013 form: "4 lane over bridge then 2 lane both directions." At 1855952986 the link 1042480238 leaves toward Highway 14 East, and the median link 981826358 arrives from the southbound side.

**Highway 21 northbound, north.** 32830951 (30.7 m) from the deck to node 369905739, where the loop off-ramp 32834326 to Highway 14 West leaves. On the deck the northbound right lane is the lane for that ramp (`turn:lanes=through|slight_right`). Then 1383376015 (119.0 m) to 369901551, where the on-ramp from Highway 14 joins, then 981826359.

**Highway 21 southbound, north.** 1383376012 (two lanes, 145.5 m) from the deck to node 1855946652, then 1383376013 and 1383376017 to 1855946682, where the off-ramp 32832238 to Highway 14 West leaves, then 174954423. 1383376012 carries `turn:lanes=through|slight_right`: the right lane is for the southbound off-ramp to Highway 14 East.

**Highway 21 southbound, south.** 42779507 (23.0 m) from the deck to node 369893419, where the loop off-ramp 32832610 to Highway 14 East leaves. Then 1383376018 (127.1 m) to 369893420, where the on-ramp from Highway 14 joins, then 981826360.

**Approach roadway width.** The export gives 9 m (ACP on cement-stabilized base, 2012). The 2013 form gives 11.000 m. Both are given; neither says which carriageway.

**Roads under the deck** (`cross_roads` in `geometry.json`, crossing points under `crossings`), south to north, distances along the mapped deck from its south end:

- Loop ramp, Highway 21 southbound to Highway 14 East (Wainwright), 32832610. About 18.8 m. Runs east under the deck as an acceleration lane beside Highway 14 eastbound.
- Highway 14 eastbound, 1042480237. Two lanes, 100 km/h, `maxheight=5.4`. About 26.2 m.
- Highway 14 westbound, 1042480239. Two lanes, 100 km/h, `maxheight=5.4`. About 56.1 m. Its centreline is 30.0 m north of the eastbound one at the deck. The pier stands in the median between them (Mapillary frames).
- Loop ramp, Highway 21 northbound to Highway 14 West (Edmonton), 32834326. About 62.0 m. Runs west under the deck beside Highway 14 westbound.

Alberta locates the deck over Highway 14 "14:04 L1 7.277, 14:06 R1 0.004". No source gives the width of Highway 14 under the deck or which span each roadway passes under.

## Deck

**Elevation.** No deck elevation above sea level, and no vertical datum, is published. The export's DECK_HEIGHT is 7.3, but the export does not define that field, its unit or its datum. It is not used as an elevation. ELEVATION_LEVEL is 1. STRUCTURE_GRADE_PERCENT is blank. There is no river here.

**Height above the road underneath.** Not published. The 5.5 m, 5.42 m, 5.58 m and 5.48 m figures are clearances, and 5.3 m and 5.4 m are postings; none is a deck height.

**Thickness.** Not published. The 2013 form gives the wearing surface as "CONCRETE - CONVENTIONAL CHIP SEAL COAT", 50 mm thick. The export now gives "CONCRETE;SILICA FUME;CHIP SEAL COAT".

**Width.** Gross deck width 23.5 m, total clear roadway 20.1 m (export). The 2013 form also gives 20.1 m. CLEAR_ROADWAY_L1 and CLEAR_ROADWAY_R1 are blank. No source gives the width of each direction or of the median on the deck. The Strathcona County work list names a "centre concrete median" on the overpass; its width is not given. OpenStreetMap puts the two Highway 21 centrelines 8.9 m apart. That is a mapped spacing, not a width.

**Lanes.** Four on the deck, two each way (2013 form; OpenStreetMap `lanes=2` on both deck ways). In each direction the right lane is the exit lane for the loop ramp just beyond the deck. Speed 100 km/h (mapper tag). Lane and shoulder widths are not published.

**Barriers and edges.** Standard curbs, galvanized steel tube rail on posts (2013 form). Guardrail on the approaches, 57 m, turn-down ends. No deck drains.

**Joints.** Gland-type expansion joints at both abutments and the pier. Gaps at 3 °C: 73 mm south abutment, 77 mm pier, 80 mm north abutment (2013 form).

**Crossfall and longitudinal grade.** Not published. The approach alignment is a "Crest curve" (2013 form), without numbers. The form also records "approx. 75mm Neg. Camber under snow loads" in the girders.

## Still missing

- Deck elevation above sea level and its datum. Soffit elevation. Height from the deck to Highway 14. What the export's DECK_HEIGHT 7.3 measures.
- Girder depth, the FC section shape, girder spacing, and deck thickness.
- Skew (blank in the export and on the form).
- Pier dimensions: wall length and thickness, flare, cap height. Abutment and wingwall heights.
- Median, shoulder and lane widths inside the 20.1 m clear roadway.
- Crossfall and longitudinal grade. The crest-curve radius and the approach gradients. Where Highway 21 meets grade at each end.
- The width of Highway 14 and the ramps under the deck, and which span each passes under.
- Whether the July 2025 strike or the 2026 repairs changed any visible part (fascia girder, rail). No post-2025 photo was found.
- An openly licensed photograph. None was found. The Mapillary frames in `street/` are the only views; two show the full elevation from Highway 14.
