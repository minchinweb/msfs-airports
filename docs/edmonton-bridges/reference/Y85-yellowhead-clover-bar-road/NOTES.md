# Y85 Highway 16 / Clover Bar Road — modeling brief

Highway 16 (the Yellowhead Highway) crosses over Clover Bar Road on two decks, one per carriageway. Alberta files them as 76646-1 (visual identifier E, eastbound) and 76646-2 (W, westbound), both built in 1968 (Alberta export, status date 1 January 1968). Alberta's location text is "HIGHWAY 16 OVER CLOVER BAR ROAD INTERCHANGE, 5 KM E OF EDMONTON". Structure name CLOVERBAR 04. Municipality Strathcona County. Centre used by the project: 53.570, -113.271.

Highway 16 runs east and west on the decks. Eastbound is the south deck and westbound the north one. Each deck also carries one off-ramp lane on its outer edge: the eastbound off-ramp on the south side of the south deck, the westbound off-ramp on the north side of the north deck. Both ramps go to Clover Bar Road (exit 405; OpenStreetMap `junction:ref=405`, Wikipedia junction list). Clover Bar Road runs north and south beneath, as two one-way carriageways, with a shared-use path on its east side. North of the highway it continues as Range Road 231.

This is not:

- Y84 Highway 16 / Sherwood Drive (53.5703, -113.2954), 1.6 km west (file 76647, 2016).
- Y86 Bremner Cloverleaf, Highway 16 / Highway 21 (53.5702, -113.2461), 1.6 km east (file 75760).
- Alberta 85425-1, the 2024 CN railway bridge on Range Road 231 at 53.5745, -113.2686, 530 m north. Strathcona County says it opened at the end of 2023. Range Road 231 passes under the railway there; the OpenStreetMap bridge ways 1251031986 and 1311338382 are that structure.
- Alberta 73615-1, the 1967 Bremner CNR underpass at -113.2552, 1.0 km east.
- The 2016 sign structures 76646-3 to 76646-6. They share file 76646 but are labelled "SHERWOOD DRIVE OVER YHT" and stand 100 to 620 m from the decks.

Numbers below are cited. Where two sources disagree, both are given. Nothing was filled in by adding one figure to another. OpenStreetMap lane tags are mapper tags. OpenStreetMap sets no `maxheight` or width on any Y85 way.

## Bridge

From the Alberta export (read 2026-12-14) and the two Alberta inspection forms of 21 August 2012. The two decks have the same figures unless noted.

- **Type.** Span type PMO (UNIQUE_SPAN_TYPES). The 2012 forms give the primary span as "PM". The export does not expand either code. Alberta's 2023 Class A inspection course lists PM among "Box or voided girder units (e.g. PM, VM, RD, RM)" and among prestressed concrete girder types. No Alberta source found defines the O suffix. Deck material "Precast CONCRETE". The weathering-steel flag is blank.
- **Spans.** NUMBER_OF_SPANS_PIPES 3. Spans 10.7, 16.8 and 10.7 m. Maximum span 16.8 m. The 2012 forms give the same: "10.7-16.8-10.7".
- **Total length.** Nominal bridge length 38.2 m. THEORETICAL_BRIDGE_LENGTH is blank.
- **Girders.** "Number Of Girders : 66" on each 2012 form. The form does not split that count by span. The westbound form labels girders up to G20 by span ("SP3 G20", "S2, G15", "SP2G9"). The eastbound form notes "Slight sag in exterior girders" and "Cracks in poured connection @ fascia over piers". Girder depth is not published.
- **Piers.** Three spans means two piers. Pier type PIER-COLUMN (2012 forms). Pier cap and shaft concrete (export). PIER_SHAFT_TYPE is blank. The eastbound form names "column 1 in east pier" and "column 3", "column 4" and "column 5" of the west pier, so the west pier has at least five columns. Both forms give "Total Number of Bearing Piles : 6:6" under the pier entry; the form does not say whether that is a column count. Pier coating grey. Column diameter and cap shape are not published.
- **Abutments.** Pile foundation, treated timber piles, creosote (export). Concrete bearing seats. Concrete slope protection under the ends (2012 forms).
- **Skew.** SKEW_DEGREES is blank. The 2012 forms give "Clear Roadway/Skew 17.1 /" with the skew blank. The mapped deck ways run east–west (latitude constant to 0.00003°) and Clover Bar Road north–south, so the plan crossing is close to square. That is mapped geometry, not a published skew.
- **Clearance.** Theoretical vertical clearance under 5.3 m. Measured vertical clearance under 5.31 m. Theoretical horizontal clearance under 5.3 m (the export does not say what the horizontal figure measures). The 2012 forms give the required clearance posting as "25102 L1 5.2m, 25102 R1 5.2m", posted on both decks. OpenStreetMap sets no `maxheight` on Clover Bar Road (1273967814, 1277982999).
- **Bridge rail.** "GALVANIZED STEEL BRIDGE TUBE" on galvanized steel posts, standard concrete curbs (2012 forms). The 2023 Mapillary frame `street/mly-957905202516414.jpg` shows a tube rail on a low concrete curb along the south edge of the westbound deck.
- **Sidewalks.** None. LEFT_SIDEWALK_WIDTH and RIGHT_SIDEWALK_WIDTH are blank; both forms mark the sidewalk item X (not present).
- **Widening and rehabilitation.** The export has no rehabilitation field. Earliest substructure and superstructure dates are both 1 January 1968. The eastbound 2012 form says "Bridge widens to East"; it does not say by how much. Later work, all repair:
  - Alberta's 2024 Provincial Construction Program lists 76646-2 for bridge deck rehabilitation. Wikipedia (Alberta Highway 16) reads the entry as in design.
  - A 2025 tender for "Bridge File 76646W" (bid 11 June 2025, through the ConstructConnect aggregator) covers 717 m² of surface removal and concrete deck overlay, deck, approach slab, pier cap and column repairs.
  - Strathcona County (June 2026): "Various bridge repair items including slope, column and pier repairs" and "Milling and paving eastbound lanes at the bridge", expected complete by end of July 2026.
  - None of these describes a change to the spans, the width or the silhouette. Model the 1968 form.
- **Condition.** Last inspected 20 April 2026. Condition rating 33.3 (both). Sufficiency 42.6 (E) and 42.2 (W). Estimated replacement year 2031; "Est Rem Life < 5 yrs". No replacement project was found. Model the present structures.

**Plan lengths are not structural lengths.** The mapped deck ways are 37.9 m (eastbound), 35.3 m (eastbound ramp lane), 38.8 m (westbound) and 36.5 m (westbound ramp lane). Alberta gives 38.2 m. Use the Alberta spans for the structure and OpenStreetMap for the plan position.

**No removed or proposed structure.** File 76646 has no REMOVED or PROPOSED row. No REMOVED bridge in the export lies within 1 km. Two CANCELLED watercourse structures with no spans (00676-1 at 340 m and 76379-1 at 500 m) were never built.

## Approaches

No source gives the elevation change or the point where any road meets grade. The OpenStreetMap ways are plan geometry only. The approach chains in `geometry.json` run 400 m from each deck end. The 400 m cut is a chosen distance, not a grade point.

The eastbound 2012 form gives the approach vertical alignment as "1% grade". It does not say which approach, or whether the grade rises or falls. The westbound form leaves vertical alignment blank.

**Highway 16 eastbound, west.** 1265068226 (two lanes, 38.0 m) from the deck to node 763685345, where the eastbound off-ramp 32834951 leaves. West of that, 424853993 has three lanes; the third is the lane for the off-ramp.

**Highway 16 eastbound, east.** 61133472 (two lanes, 837.7 m). The eastbound on-ramp from Clover Bar Road (32830540) joins it about 650 m east of the deck, beyond the 400 m kept. The eastbound form says: "20.6m on east end, road goes to 3 lanes with off ramp", "Off ramp to east" and "No guardrail on East end of bridge". It does not match the OpenStreetMap layout, where the off-ramp lane is already beside the through lanes across the deck. Both are given.

**Highway 16 westbound, east.** 1289092032 (two lanes, 118.0 m) from the deck to node 369905765, where the westbound off-ramp 32833606 leaves. Then 1289092033 (three lanes) and 61014013.

**Highway 16 westbound, west.** 1099451496 (two lanes, 458.2 m). The westbound on-ramp from Clover Bar Road (32830744) joins about 590 m west of the deck. The westbound form says: "Road splits to 3 lanes - 20.3m on west end of bridge", "Off ramp to NW" and "No guardrail @ west end".

**Ramps on the decks.** The eastbound off-ramp runs 40.6 m (32834951) beside the through lanes to the deck, crosses the deck (32835450), then curves south 267.6 m (32834355) to its split at 53.568664, above the Clover Bar Road ramp terminal. The westbound off-ramp runs 119.2 m (32833606) to the deck, crosses it (32835663), then curves north 261.6 m (32833779) to its split at 53.571660. Their grades are not published.

**Approach roadway width.** The export gives 16.95 m (E) and 15.85 m (W), full-depth asphalt, surfaced 2024. The 2012 forms give 13.000 m for both. Both are given; the 2024 repaving may explain the change, but no source says so.

**Roads under the decks** (`cross_roads` in `geometry.json`, crossing points under `crossings`):

- Clover Bar Road southbound, 1277982999. One lane, 60 km/h. The west carriageway.
- Clover Bar Road northbound, 1273967814. Two lanes. The east carriageway. Its centreline is 8.4 m east of the southbound one under the south deck.
- Shared-use path 1522248890 (cycleway, foot and bicycle designated, asphalt), 6.2 m east of the northbound centreline.

Alberta locates the decks over road 25102 (L1 km 0.199 and R1 km 0.197 for E; R1 0.220 and L1 0.222 for W). The export gives no name for road 25102; the location text names Clover Bar Road. No source gives the width of Clover Bar Road under the decks or which span each carriageway passes under.

## Deck

**Elevation.** No deck elevation above sea level, and no vertical datum, is published. The export's DECK_HEIGHT is 6.4 for both decks, but the export does not define that field, its unit or its datum. It is not used as an elevation. ELEVATION_LEVEL is 1. STRUCTURE_GRADE_PERCENT is blank. There is no river here.

**Height above the road underneath.** Not published. The 5.3 m and 5.31 m figures are clearances, and 5.2 m is a posting; none is a deck height.

**Thickness.** Not published. The 2012 forms give the wearing surface as "CONCRETE - CONVENTIONAL CHIP SEAL COAT", 50 mm thick. The export now gives "CONCRETE;SILICA FUME;CHIP SEAL COAT".

**Width.** Gross deck width 18 m, total clear roadway 17.1 m, per deck (export). The 2012 forms also give 17.1 m. CLEAR_ROADWAY_L1 and CLEAR_ROADWAY_R1 are blank. No source gives the gap between the decks. OpenStreetMap puts the eastbound and westbound through centrelines 30.3 m apart. On each deck the ramp-lane centreline is 8.7 m (E) or 8.0 m (W) outside the through centreline. Those are mapped centreline spacings, not widths.

**Lanes.** OpenStreetMap: two through lanes plus one off-ramp lane on each deck. Eastbound 100 km/h, westbound 110 km/h (mapper tags). The export gives no lane count. Lane and shoulder widths are not published.

**Median and edges.** The 2012 forms give the traffic safety type as "Median/Concrete" and the curbs as standard. No drains ("No drains"). Deck joints over the piers are chip-sealed over; the abutments have a 10 mm gap to the approach slab with buffer angles.

**Sidewalk or path.** None on either deck.

**Crossfall and longitudinal grade.** Not published.

## Which Alberta structures are Y85, and why

76646-1 and 76646-2 are the only in-service bridges in the export within 500 m of the centre, apart from the 1990 culvert 85485-1 (200 m north, on a local road over a watercourse). Their location text names Highway 16 over the Clover Bar Road interchange, and both are located on Highway 16 (R1 and L1) over road 25102.

- 76646-1 (E). Located on 16:18 R1 km 6.660, the eastbound roadway. Export point 53.570043, -113.270835: 2.8 m from the eastbound deck way 61014992 and 11.6 m from the ramp lane 32835450. It is 27.4 m from the nearest westbound deck way. Assigned 61014992 and 32835450.
- 76646-2 (W). Located on 16:18 L1 km 6.579, the westbound roadway. Export point 53.570250, -113.270839: 4.4 m from the westbound deck way 32831333 and 12.3 m from the ramp lane 32835663. It is 25.9 m from the nearest eastbound deck way. Assigned 32831333 and 32835663.

Each structures-layer point is 1.3 m from its export point. The 2012 forms give older kilometre points (R1 5.709, L1 5.715) on the same control section.

## Still missing

- Deck elevation above sea level and its datum. Soffit elevation. Height from the deck to Clover Bar Road. What the export's DECK_HEIGHT 6.4 measures.
- Girder depth, girder count per span, and deck thickness. What the O in PMO means.
- Skew (blank in the export and on the forms).
- Number of columns per pier (at least five on the west pier; the "6:6" figure is unexplained), column diameter, pier-cap shape and height. Pier positions along the deck. Abutment wall heights.
- The gap between the two decks. Barrier, shoulder, median and lane widths inside the 17.1 m clear roadway. How far, and where, the eastbound deck "widens to East".
- Crossfall and longitudinal grade. Which approach the "1% grade" applies to.
- Where Highway 16 and the off-ramps meet grade, and the gradient of each approach.
- The width of Clover Bar Road under the decks, and which span each carriageway and the path pass under.
- An openly licensed photograph of the structures. None was found. The Mapillary frames in `street/` show only the westbound deck top and rail; none was taken under the decks.
