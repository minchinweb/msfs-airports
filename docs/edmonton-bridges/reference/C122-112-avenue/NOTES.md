# C122 112 Avenue grade separation — modeling brief

112 Avenue NW crosses over Wayne Gretzky Drive on this bridge. It was built in 1972 (Alberta export; City of Edmonton). Alberta files it as 02428-1, "112AVE / CAPILANO GRADE SEPARATION ( B139 )". B139 is the City of Edmonton structure number. Centre used by the project: 53.5629, -113.4465. The City gives the project location as 53.56293, -113.44656.

The bridge is being rehabilitated now. Work began in spring 2026 and is expected to finish in 2027 (City of Edmonton project page, September 2026 update). Model the finished state where the City describes it, and the present structure otherwise.

Directions of travel:

- 112 Avenue runs roughly east-north-east to west-south-west on the deck.
- 22916485 is eastbound. Its nodes run west to east. It has no lane count in OSM.
- 46480658 is westbound, three lanes. Its nodes run east to west.
- 1070500640 is the sidewalk on the south side. 1070500645 is a cycleway (bicycle and foot designated) on the north side.
- Wayne Gretzky Drive runs underneath, roughly north-west to south-east.

This is not:

- C121 Ada Boulevard, 390 m south-east on the same road.
- C123 Grant Moellmann Bridge, 1.4 km north.
- The ramps of the 112 Avenue interchange. They join 112 Avenue at grade and do not pass under the deck.
- Alberta 77978-1, a CANCELLED "STANDARD BRIDGE" row 339 m away.

## Bridge

**Type.** Span type FC (export). The Alberta Bridge Load Evaluation Manual (v1.1, 2016) defines FC as pre-tensioned precast concrete channel girders "placed side by side and connected together with connector bolts and shear keys". They were built in Alberta from about 1963 to 1975, in spans of 10.7 to 36.6 m, in depths of 1041, 1143, 1168 and 1270 mm. They are typically simple spans, though some were made continuous for live load with a concrete deck over the piers. The same manual says Alberta's system also files precast prestressed concrete frames as FC. No drawing says which depth, or whether the spans are continuous, at this bridge.

**Spans.** Three spans: 13.4, 33.5 and 13.4 m (export). Nominal length 60.3 m. These are the metric values of 44, 110 and 44 ft. THEORETICAL_BRIDGE_LENGTH is blank.

**Skew.** 16° (export).

**Girder depth.** Not published for this bridge. The FC range is 1041 to 1270 mm (manual).

**Piers.** Two piers. Concrete cap and concrete shaft (export). PIER_SHAFT_TYPE is blank.
- The 2018 Mapillary frames (`street/mly-141722014553889.jpg`, `street/mly-2944136032539162.jpg`) show each pier as a row of square concrete columns under a cap, one row on each side of Gretzky Drive.
- In those frames the 33.5 m span crosses both carriageways and the median barrier with no pier between them. No source states this.
- The column count and size are not published.

**Abutments.** Spread footing foundation, concrete (export). The short end spans sit over the side slopes of the cutting (Mapillary frames).

**Clearance.** All clearance fields are blank. OSM tags maxheight=4.8 on the southbound way 46480633 and 5.1 on the northbound way 1225842969. These are mapper tags. A yellow clearance sign hangs on each fascia in the 2018 frames; its figure is not legible at 1024 px.

**Rehabilitation history.**
- First rehabilitation in 1997 (City project page; City display boards, April 2026).
- Second rehabilitation, 2026 to 2027. It addresses "poor road condition and corroded bridge rails" and "deteriorated bridge elements". It adds "a new shared pathway to the north side of the bridge" and is meant to extend the bridge's life "for at least another 30 years" (City project page).
- The design shown on the City's boards has two travel lanes in each direction, dedicated left-turn lanes, a sidewalk kept on the south side, and the new shared pathway on the north side.
- Phase 1 was in 2026 and phase 2 is in 2027, with traffic shifted to one side of the bridge at a time. All lanes reopen in winter.
- The export still gives the 1972 substructure and superstructure dates and has no rehabilitation field. The wearing surface is "CONCRETE;SILICA FUME" (export).

**Condition.** Condition 33.3, sufficiency 34.5. Last inspected 25 July 2024. Estimated replacement year 2030. Replacement cost $10 million (export). Those ratings are from before the 2026 work.

## Approaches

No source gives an approach grade or where 112 Avenue meets grade. In `geometry.json` each approach follows 112 Avenue to the first node at or past 400 m. That is a chosen cut, not a grade point.

- **West.** Eastbound arrives on 472614761, 46480573, 472614764 and 201333202. Westbound leaves on 472614763, 46480655, 1423954105 and 472614766.
- **East.** Eastbound leaves on 22916484, 472614765, 1275486733 and 261605011. Westbound arrives on 261605009, 472614762, 1275509718 and 31881219. East of about 175 m both directions share the two-way ways 1528879212 and 1429108883 (cut).
- Ten interchange ramp ways meet 112 Avenue near the deck ends. They are not kept.

**Road under the deck** (`under` in `geometry.json`):

- 46480633: Wayne Gretzky Drive southbound, two lanes, 80 km/h, maxheight=4.8 (mapper tag). Kept 537 m of 732 m.
- 1225842969: Wayne Gretzky Drive northbound, three lanes, 80 km/h, maxheight=5.1 (mapper tag). Kept 635 m of 728 m.
- Along the eastbound deck line (63.6 m mapped, from its west end), the southbound carriageway crosses at 25.1 m and the northbound at 36.4 m.
- A concrete median barrier separates them (Mapillary frames).

## Deck

**Elevation.** No deck elevation above sea level and no datum are published. The export gives DECK_HEIGHT 7.3 with no unit or definition. ELEVATION_LEVEL is 1. Neither is used as an elevation.

**Height above the road.** Not published.

**Thickness.** Not published. Deck material is precast concrete (export DECK_MATERIAL_DESCRIPTION).

**Width.**
- Clear roadway 25.6 m. Gross deck width 33.2 m (export). Those are from before the 2026 work. No width after the rehabilitation is published.
- Sidewalk widths are blank in the export.
- On the mapped ways the eastbound and westbound lines are 16.7 m apart. The south sidewalk line is 7.2 m south of the eastbound line, and the north cycleway line 5.9 m north of the westbound line. Those are mapping spacings, not widths.

**Lanes.** Westbound three lanes in OSM, with `cycleway:right=shoulder`. Eastbound has no lane count. 50 km/h. After the rehabilitation: two travel lanes each way plus left-turn lanes (City boards). Lane widths are not published.

**Sidewalks.** South sidewalk kept. North shared pathway new in the 2026 to 2027 work (City). OSM already maps a north cycleway (1070500645).

**Barriers.** The 2018 frames show a concrete parapet with a blue metal railing on each fascia. The 2026 to 2027 work replaces the corroded bridge rails (City). The new rail colour and height are not published.

**Crossfall and grade.** Not published.

## Which Alberta structure is C122, and why

The export point for 02428-1 is 3.0 m from 22916485, 4.6 m from the south sidewalk and 20.5 m from 46480658. The name, the 112 Avenue description and the 1972 date match the City's project page. Alberta 02428-3 is a PROPOSED sign tube under the same file number, near C121. It is not modelled.

## Still missing

- Deck elevation above sea level and its datum. Measured clearance over Gretzky Drive. What DECK_HEIGHT 7.3 measures.
- FC girder depth, the number of girders, and whether the spans are continuous.
- Pier column count, size and spacing, and the cap shape.
- The deck width, lane layout, railing type and path width after the 2026 to 2027 rehabilitation.
- Approach grades and abutment heights. Crossfall.
- An openly licensed photograph. None was found.
