# R312 Capilano Bridge — modeling brief

Capilano Bridge carries Wayne Gretzky Drive (the former Capilano Freeway) over the North Saskatchewan River. It opened in 1969 (Alberta export; Wikipedia). Alberta files it as 76741-1, "CAPILANO BRIDGE ( B112 )", and B112 is the City of Edmonton structure number. Centre used by the project: 53.556, -113.439. The Alberta point is at 53.55456, -113.43806, at the south end of the deck.

Directions of travel:

- The road runs roughly north-north-west to south-south-east across the river.
- OSM way 22916480 carries the northbound lanes. Its nodes run south to north.
- OSM way 22916482 carries the southbound lanes. Its nodes run north to south.
- OSM way 209949968 is a two-way cycleway (bicycle and foot designated) on the west edge of the deck, beside the southbound lanes.
- The south end is Capilano and Forest Heights. The north end is Virginia Park and Highlands (Wikipedia).

This is not:

- R313 Capilano footbridge (53.563, -113.419), a separate river footbridge 1.4 km east.
- Alberta 76779-1 "CAPILANO PED", a 10.5 m trail bridge over a watercourse, 35 m from the R312 centre.
- B113 (Alberta 76873-1), the green pedestrian overpass over Gretzky Drive at 104A Avenue (53.546).
- B115 (Alberta 82183-1), the Highlands pedestrian tunnel.
- C120 106 Avenue, C121 Ada Boulevard, C122 112 Avenue or C123 Grant Moellmann. Each of those has its own folder.
- R311 Dawson (53.549, -113.467).

Numbers below are cited. Where two sources disagree, both are given. Nothing was filled in by adding one figure to another.

## Bridge

**Type.** Span type WG in the Alberta export. The Alberta Bridge Load Evaluation Manual (v1.1, 2016) defines WG as welded steel girders, which "may be 'I' girders or 'box' girders". Structurae calls the bridge a box girder bridge with steel girders, steel cross beams and a reinforced concrete deck. Structurae shows no source. No drawing or paper confirms I or box girders. WEATHERING_STEEL is blank. The 2014 photograph (`photos/east-elevation-piers-2014.jpg`) shows red-painted steel under the deck, on bearings on top of the piers.

**Spans.** Five spans: 45.7, 61.0, 76.2, 61.0 and 45.7 m (Alberta export). These are the metric values of 150, 200, 250, 200 and 150 ft. Nominal length 289.6 m. The export also gives THEORETICAL_BRIDGE_LENGTH 311.2 m. Structurae gives a total length of 311.3 m. Wikipedia gives 290 m and does not cite it. ISL Engineering says "a 290m long structure". The export does not say which span is over the main channel. On the mapped ways the river centreline crosses 22916480 138.8 m from its south end and 152.3 m from its north end. That is near the middle of a symmetric layout, but no source says the 76.2 m span is over the channel.

**Girder depth.** Not published.

**Piers.** Four piers, from five spans. Concrete cap and concrete shaft (export). PIER_SHAFT_TYPE is blank.
- `photos/east-elevation-piers-2014.jpg` (2014, from the north-east bank) shows the piers nearest the north bank.
- Each pier in that frame is two separate rectangular concrete shafts, one under each side of the deck. At the pier behind, the two shafts are joined by a low wall near the waterline. The girders sit on bearings on top of the shafts.
- The number of shafts per pier, the shaft size and the wall height are not published. Which piers stand in water is not published.

**Abutments.** Pile foundation, steel (export).

**Clearance.** Every clearance field in the export is blank. No navigation clearance is published.

**Rehabilitation.** The City hired ISL Engineering in 2000 to assess the bridge. The life-cycle analysis chose "full deck replacement" (ISL Engineering project page, archived July 2011).
- ISL did the design from 2002. The work was finished in fall 2004 and cost $7.2 million.
- Four lanes stayed open from 6 AM to 8 PM throughout. The new deck was placed in 27 concrete pours.
- The contractor switched to "precast prestressed deck panels as formwork" that are part of the finished deck. Ducting was installed for a future anti-icing system.
- ISL says the bridge "accommodates six traffic lanes (65,000 vpd) and a sidewalk/bikeway".
- No widening is recorded. The export's earliest substructure and superstructure dates are both 1969. It has no rehabilitation field.
- The present wearing surface is polymer-modified asphalt (export). The deck material is precast concrete (DECK_MATERIAL PCONC). That fits ISL's precast panels.

**Recent work.** Wikipedia says the sidewalk closed in June 2021 for about two months. Its source (CTV, 9 June 2021, "City, Capilano residents at odds over footbridge closure") is about a footbridge, so it may describe R313, not this bridge. It is not used here. The City's "Capilano Bridge Trail (Southwest)" project repaired about 100 m of riverside trail roughly 250 m west of the bridge (2022). It is not bridge work. No City project page for a newer rehabilitation of B112 was found.

**Condition.** Condition 33.3, sufficiency 44.6. Last inspected 13 September 2025. Estimated replacement year 2029. Replacement cost $62.67 million (export).

## Approaches

No source gives an approach gradient, an elevation change, or where either end meets grade. The OSM ways are plan geometry only. In `geometry.json` each approach is followed along Wayne Gretzky Drive and cut at the first node at or past 400 m from the deck end. The 400 m cut is a chosen distance, not a grade point.

**South end (Capilano side).**
- Northbound arrives on 297774806, 297774807 and 1225842970. 297774806 passes under C120 (106 Avenue) about 580 m south of the deck, beyond the 400 m cut.
- Southbound leaves on 1225842974, then 22916481, which passes under C120 about 575 m south of the deck.
- `street/mly-2923774664566427.jpg` (2018) looks north from the northbound lanes 52 m south of the deck. A "Bridge ices" sign and the overhead sign gantry are in view.

**North end (Highlands side).**
- Northbound leaves on 22952020 (313.2 m), then 1285921051, which passes under C121 (Ada Boulevard) about 410 m north of the deck.
- Southbound arrives on 297774808 (419.5 m), which passes under C121 about 414 m north of the deck. `photos/north-approach-from-northeast-2022.jpg` shows this end curving down from the north-east.

**Under the deck** (`under` in `geometry.json`):
- The North Saskatchewan River centreline 687268133. It is a mapper line from LANDSAT, not a bank or a water level.
- Riverside trails: 1177285706 passes under the south end, about 7 m from the end of 22916480. 75741174 and 512371441 pass under the north end. 512175150 is tagged disused.
- A private golf-course path, 1103990706, passes under the north end.

## Deck

**Elevation.** No deck elevation above sea level and no vertical datum are published. The export gives DECK_HEIGHT 20.7 with no unit or definition. ELEVATION_LEVEL is 1. Neither is used as an elevation here. Environment Canada gauge 05DF001 uses an assumed datum, so its readings are not converted.

**Height above the river.** Not published.

**Thickness.** Not published. The rebuilt deck is cast-in-place concrete on precast prestressed panels (ISL). No thickness is given.

**Width.**
- Clear roadway 21.9 m. Gross deck width 29.3 m (export).
- CLEAR_ROADWAY_L1 and R1 are blank. LEFT_SIDEWALK_WIDTH and RIGHT_SIDEWALK_WIDTH are blank.
- On the mapped ways the two carriageway lines are 9.8 m apart, and the cycleway line is 9.7 m west of the southbound line. Those are mapped centreline spacings, not widths.

**Lanes.** Six lanes: three northbound and three southbound (OSM; Wikipedia; ISL). Speed limit 80 km/h (mapper tag). Lane widths are not published.

**Median.** The Mapillary frames from 2018 (`street/mly-1590407461156019.jpg`, `street/mly-145529474222029.jpg`) show a concrete barrier between the carriageways. Its width is not published.

**Sidewalk or path.** One shared path on the west side. OSM tags the southbound way `sidewalk:right=separate` and the northbound way `sidewalk=no`. ISL calls it "a sidewalk/bikeway". Its width is not published.
- `photos/east-elevation-piers-2014.jpg` shows a railing above the barrier on the far (west) side and a plain concrete parapet on the near (east) side.
- `street/mly-145529474222029.jpg` shows the same from the southbound lanes: a concrete barrier with a metal railing on top, on the right (west).
- A tall cream concrete fascia covers the east edge of the deck in the 2014 photograph. It shows vertical joints and crack staining.

**Crossfall and longitudinal grade.** Not published. STRUCTURE_GRADE_PERCENT and skew are blank.

**Lighting.** Davit light standards on both sides of the deck are visible in the photographs. Their spacing is not published.

## Which Alberta structure is R312, and why

The export point for 76741-1 is 2.9 m from 22916480, 12.7 m from 22916482 and 23.2 m from the cycleway 209949968. The name, the river crossing, the five spans and the 1969 date all match. No other major bridge in the export lies within 450 m except 76779-1 (the CAPILANO PED trail bridge) and 82183-1 (the Highlands tunnel).

## Still missing

- Deck elevation above sea level and its datum. Soffit elevations. Low-water level and navigation clearance.
- Whether the girders are I or box sections, how many there are, and their depth at the piers and at mid-span.
- Pier dimensions, the number of shafts per pier, the wall between them, and which piers stand in the water.
- Which span is over the main channel (the mapped river line suggests the centre span; no source states it).
- What DECK_HEIGHT 20.7 measures.
- Barrier and railing heights, median width, the width of the west path, lane and shoulder widths, crossfall and grade.
- Any work on the bridge after 2004.
- An openly licensed side elevation of the whole bridge, a view of the south piers, and an underside view.
