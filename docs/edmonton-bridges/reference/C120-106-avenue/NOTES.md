# C120 106 Avenue grade separation — modeling brief

106 Avenue NW crosses over Wayne Gretzky Drive (the Capilano Freeway) on this bridge, at the south end of the Capilano corridor. It was built in 1968 (Alberta export). Alberta files it as 76765-1, "106 AVE GRADE SEPARATION ( B111 )". B111 is the City of Edmonton structure number. The export describes it as "106 AVENUE OVER CAPILANO FREEWAY INTERCHANGE". Centre used by the project: 53.5493, -113.4387. R312 Capilano Bridge is about 650 m to the north.

Directions of travel:

- 106 Avenue runs east and west on the deck. Wayne Gretzky Drive runs north and south underneath.
- Eastbound is two OSM ways in a row, split at node 8661014515: 22916478 (two lanes) then 934518280 (three lanes: left, through, through). Their nodes run west to east.
- 136459213 is westbound (two lanes, foot=no). Its nodes run east to west.
- 1265881515 is a concrete footway (bicycle=yes) on the south side.

This is not:

- B113 (Alberta 76873-1), the green arched pedestrian overpass over Gretzky Drive at 104A Avenue, about 420 m south. It is in the 2007 photo in `photos/`, in the distance.
- R312 Capilano Bridge, C121 Ada Boulevard, C122 112 Avenue or C123 Grant Moellmann.
- The ramps that join 106 Avenue at each end of the deck. They do not pass under it.

Numbers below are cited. Where two sources disagree, both are given.

## Bridge

**Type.** Span type PB (Alberta export). The Alberta Bridge Load Evaluation Manual (v1.1, 2016) defines PB as precast pre-tensioned box girder segments "joined together with cast-in-place concrete joints in the field" and post-tensioned into continuous spans of 38 to 50 m. The same manual says PB girders "have been constructed in Alberta since approximately 1980". This bridge is filed as 1968. The code and the date do not agree. Both are given; no drawing was found to settle it. Deck material is precast concrete (export).

**Spans.** Three spans: 19.8, 48.8 and 13.7 m (export). Nominal length 82.3 m. The export also gives THEORETICAL_BRIDGE_LENGTH 94.5 m. The export does not say which end the 19.8 m span is at.

**Skew.** -21° (export).

**Girder depth.** Not published.

**Piers.** Two piers. Concrete cap and concrete shaft (export). PIER_SHAFT_TYPE is blank.
- The Mapillary frames from 2018 show each pier as a row of separate rectangular concrete columns under the deck.
- `street/mly-930219074482791.jpg` (looking south) shows three columns at the east pier and two at the west pier.
- In those frames both piers stand outside the Gretzky Drive carriageways. The long span crosses both carriageways and the median barrier. The column count and size are not published.

**Abutments.** Pile foundation, steel (export).

**Clearance.** All clearance fields in the export are blank. OSM tags maxheight=5.3 on both Gretzky ways under the deck. That is a mapper tag, not a published clearance.

**Utilities.** UTILITY_ATTACHMENT is "UTIL-POWER POWER UTILITIES" (export).

**Rehabilitation.** Alberta Major Projects lists "106 Avenue Bridge over Wayne Gretzky Drive": rehabilitation of the existing bridge "to improve safety, increase load carrying capacity, and improve the condition of the various bridge components". Schedule 2018 to 2019. Estimated cost $24.0 million. Stage: completed.
- A ConstructConnect tender listing gives the scope: deck rehabilitation, partial-depth concrete repairs, concrete barrier and bridge rails, and sidewalk widening. It also covers road work on 106 Avenue from 75 Street to Hardisty Drive.
- It lists 1,500 m² of bridge deck repair and 158 m³ of Class HPC concrete. Bid date 31 May 2018, start 30 July 2018.
- No widening of the roadway is recorded. The export still gives the 1968 substructure and superstructure dates.
- The wearing surface is "ACP;HRM W PROTECTION BOARD;HOT" (export): hot asphalt over a hot rubberized membrane with protection board.

**Condition.** Condition 50.0, sufficiency 52.0. Last inspected 24 July 2024. Estimated replacement year 2036. Replacement cost $9.96 million (export).

## Approaches

No source gives an approach gradient or where 106 Avenue meets grade. In `geometry.json` each approach follows 106 Avenue to the first node at or past 400 m from the deck. That is a chosen cut, not a grade point.

- **West.** Eastbound arrives on 136459225 (248.7 m). Westbound leaves on 472519302, 136459217, 934518275 and 472519304. About 250 m west of the deck (near -113.4430) both directions merge into the two-way 934518271 and 934518279.
- **East.** Eastbound leaves on 22916479 (cut at 434 m of its 443 m). Westbound arrives on 472519303, 472519301 and 136459220.
- The ramps 136459219, 934518282, 31883421, 472519305 and 472519307 join at the deck ends and are not kept.
- `photos/gretzky-drive-south-from-deck-2007.jpg` shows grassed embankment slopes beside Gretzky Drive below the deck. Their heights are not published.

**Road under the deck** (`under` in `geometry.json`):

- 22916481: Wayne Gretzky Drive southbound, two lanes, 80 km/h, maxheight=5.3. Nodes north to south.
- 297774806: Wayne Gretzky Drive northbound, two lanes, 80 km/h, maxheight=5.3. Nodes south to north.
- Both are kept for 250 m or more either side of the crossing.
- On the eastbound deck line (86.5 m mapped, west to east), the southbound carriageway crosses at 41.5 m and the northbound at 53.3 m. On the westbound line the figures are the same within 0.2 m, measured from its west end.
- A concrete median barrier separates the two carriageways (2007 photo and the 2018 Mapillary frames).

## Deck

**Elevation.** No deck elevation above sea level and no datum are published. DECK_HEIGHT is blank and ELEVATION_LEVEL is 1 (export).

**Height above the road.** Not published.

**Thickness.** Not published.

**Width.**
- Clear roadway 18.9 m. Gross deck width 22.9 m (export).
- CLEAR_ROADWAY_L1, R1 and both sidewalk widths are blank.
- OSM tags width=7 on 22916478 and 136459213 and width=10.5 on 934518280. These are mapper tags, not published widths.
- The mapped eastbound and westbound lines are 11.9 m apart. The footway line is 4.3 m south of the eastbound line.

**Lanes.** Two lanes westbound. Eastbound has two lanes on the west part and three on the east part (left turn, through, through), all on the deck (OSM). 50 km/h. Lane widths are not published.

**Sidewalk.** One sidewalk, on the south side (OSM 1265881515, concrete, bicycle=yes). The eastbound ways are tagged `sidewalk:right=separate` and the westbound way `sidewalk:both=no`. The 2018 rehabilitation included "sidewalk widening" (ConstructConnect). Its width is not published.

**Barriers.** The Mapillary frames show a concrete parapet with a metal railing on top, on the fascia. The 2018 work replaced the "concrete barrier and bridge rails" (ConstructConnect). Most frames are from July and August 2018, before or at the start of that work. `street/mly-207472511199516.jpg` is from November 2018. Heights are not published.

**Crossfall and grade.** Not published. STRUCTURE_GRADE_PERCENT is blank.

## Which Alberta structure is C120, and why

The export point for 76765-1 is 0.2 m from 22916478, 12.2 m from 136459213 and 4.1 m from the footway. The name, the 106 Avenue description and the 1968 date match. The only other structure in the export within 450 m that crosses Gretzky Drive is 76873-1 (B113, the pedestrian overpass), 423 m away. Alberta 76765-2 is a PROPOSED sign tube labelled "CALGARY CITY ID - 1048". It is not modelled.

## Still missing

- Deck elevation above sea level and its datum. Measured clearance over Gretzky Drive.
- Girder type and depth: what the PB code means for a 1968 structure, and whether the main span is box girders.
- Which end has the 19.8 m span and which the 13.7 m span.
- Pier column count, size and spacing, and the cap shape.
- Abutment and embankment heights. Approach grades.
- Barrier and railing heights, sidewalk width after the 2018 widening, lane widths, crossfall.
- An openly licensed photograph of the bridge's side elevation. Only the view from the deck was found.
