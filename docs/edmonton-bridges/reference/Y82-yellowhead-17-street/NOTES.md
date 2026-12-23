# Y82 Yellowhead / 17 Street — modeling brief

Edmonton, east end, exit 400 on Yellowhead Trail (Highway 16), signed 400A (Wikipedia junction list). Centre used by the project: 53.5700, -113.3631. 17 Street NW runs from south-southwest to north-northeast. It crosses the two Yellowhead carriageways on two separate road decks: the south deck over the eastbound lanes and the north deck over the westbound lanes. In OpenStreetMap the street is two lanes, one in each direction, at 60 km/h. Between the carriageways the CN Camrose Subdivision and the Brettville Junction track meet in the median. Three CN rail bridges carry them over the Yellowhead just west of 17 Street, one over the eastbound lanes and two over the westbound lanes.

Five Alberta files are Y82 (reasons under "Which Alberta structures"):

| Alberta file | City no. | OSM way | What | Built |
| --- | --- | --- | --- | --- |
| 76653-1 | B133 | 32831931 | 17 Street, north deck, over Yellowhead westbound | 1973 |
| 76654-1 | B142 | 32830603 | 17 Street, south deck, over Yellowhead eastbound | 1972 |
| 76655-1 | B134 | 37844435 | CN Camrose Subdivision over Yellowhead eastbound (Cloverbar 15) | 1972 |
| 82181-1 | B058 | 23426680 | CN Brettville Junction track over Yellowhead westbound (CNR East Leg) | 1955 |
| 73798-1 | B050 | 23426674 | CN Camrose Subdivision over Yellowhead westbound (Cloverbar 16) | 1952 |

**Present-day state, 14 December 2026.** The City of Edmonton closed both 17 Street decks to all traffic on 22 October 2026. Demolition of the south deck (B142) began in late October 2026. The City schedules the demolition of the north deck (B133) for 2027 and the new westbound superstructure for 2028. The City says it will then join the two new structures (B533 and B534). Do not model B142 as standing. No source confirms what was left of it on 14 December 2026. The north deck and the three rail bridges stand. The Alberta export still lists all five as IN SERVICE. OpenStreetMap still maps both road decks.

This is not:

- R316 Beverly Bridge (53.5709, -113.3732), R317 Clover Bar Bridge (53.5721, -113.3720) or R318 Clover Bar railway bridge (53.5731, -113.3710). Those are the river crossings about 600 m west. None of their spans, widths or piers apply here.
- H50 Henday / Yellowhead east (53.568, -113.345), the system interchange 1.2 km east (Alberta files 76652, 76650, 78972). Its ramps 445403686, 478369253, 496887709 and 1286221471 reach the 17 Street decks. Ramp 478369253 passes under the north road deck and both north rail bridges. Those ramps are H50's, recorded in `geometry.json` only as neighbours.

Numbers below are cited. Where two sources disagree, both are given. Nothing here was filled in by adding one figure to another. OpenStreetMap width tags are mapper tags. They are not structural widths.

## Bridge

**17 Street north deck, B133, Alberta 76653-1.** Three spans: 18.3 m, 32 m and 16.8 m. Nominal length 67.1 m. Theoretical bridge length 75.6 m. Both lengths are in the same export row. Span type RB. Concrete pier caps and pier shafts. Concrete deck, polymer-modified asphalt wearing surface. Skew 40°. Built 1973. Condition rating 44.4, last inspected 5 July 2023 (Alberta export).

The City's demolition drawing shows two piers between two abutments. Each pier is a column on a pile cap over piles. The middle span crosses the Yellowhead westbound through lanes. The north span crosses the westbound ramp, which is H50's way 478369253. There is an existing MSE wall at the north abutment (City information boards, fall 2026).

**17 Street south deck, B142, Alberta 76654-1. Under demolition; do not model as standing.** Three spans: 15.2 m, 30.5 m and 12.2 m. Nominal length 57.9 m. Span type RB. Concrete pier caps and shafts, concrete deck, polymer-modified asphalt. Skew 26°. Built 1972. Alberta records a build cost of $210,000, marked as an estimate (Alberta export). The demolition drawing shows two pier columns on piles and two abutments on piles, with the eastbound Yellowhead in the middle span (City information boards). A Mapillary frame from 20 October 2018 shows a concrete deck with a railing, a fascia painted yellow, and pier rows of round columns (`street/mly-821776702097177.jpg`). The number of columns per pier is not published.

**CN rail bridge over eastbound, Alberta 76655-1 (Cloverbar 15, B134).** Three welded steel girder spans: 15.2 m, 27.4 m and 12.2 m. Nominal length 54.8 m. Concrete pier caps and shafts. Timber deck, pressure-treated creosote. No skew is recorded. Built 1972. Owner Canadian National Railways, managed by Edmonton (Alberta export). A 2018 Mapillary frame shows a steel girder span with "CN" on the fascia, on concrete column bents (`street/mly-198231418627182.jpg`).

**CN rail bridge over westbound, east track, Alberta 82181-1 (CNR East Leg, B058).** Three rolled steel girder spans: 12.6 m, 21.4 m and 10.4 m. Nominal length 44.4 m. Concrete pier caps; no pier shaft material is recorded. Timber deck, creosote. No skew is recorded. Built 1955 (Alberta export).

**CN rail bridge over westbound, west track, Alberta 73798-1 (Cloverbar 16, B050).** Three rolled steel girder spans: 9.8 m, 21.3 m and 9.8 m. Nominal length 40.9 m. Concrete pier shafts; no pier cap material is recorded. Timber deck, creosote. Skew −25°. Built 1952 (Alberta export).

On 15 November 2014 CN closed the westbound Yellowhead at 17 Street to "replace the existing rail bridge span" (Global News). The article does not say which of the two westbound rail bridges, or what the new span is. The Alberta export still gives 1955 and 1952 as the superstructure years.

**Girder depth.** Not published for any of the five.

**Clearance.** Theoretical vertical clearance under each structure, from the Alberta export:

| File | Vertical | Horizontal |
| --- | --- | --- |
| 76653-1 | 5.5 m | 5.5 m |
| 76654-1 | 5.4 m | 5.4 m |
| 76655-1 | 5.5 m | 5.5 m |
| 82181-1 | 4.7 m | 4.7 m |
| 73798-1 | 4.8 m | 4.8 m |

The export gives no measured clearance for any of the five. The vertical and horizontal theoretical figures are equal in every row. The export does not say what the horizontal figure measures.

**Sidewalks.** None recorded. The export's left and right sidewalk widths are blank for all five. OpenStreetMap maps no footway on either 17 Street deck.

**Plan lengths are not structural lengths.** The OpenStreetMap bridge ways are 73.4 m (north road deck), 64.4 m (south road deck), 59.7 m (76655), 56.3 m (82181) and 61.8 m (73798). Every one is longer than its Alberta nominal length. Use the Alberta spans for structure. Use OpenStreetMap for the plan position.

## Approaches

No source gives a gradient, an elevation change, or a point where any road or track meets grade. The OpenStreetMap ways are plan geometry only. Every way in `geometry.json` matched the live OpenStreetMap API on 14 December 2026, node for node.

**17 Street, south end.** Way 32835652, 36.0 m, two lanes, runs from 116 Avenue NW to the south end of the south deck. One-way links 166622279 and 166622287 join 116 Avenue to 17 Street there. South of 116 Avenue, 17 Street is four lanes (way 459312888). The City's drawing of B142 shows a sloped headslope down from each abutment. No slope is dimensioned.

**17 Street, between the decks.** Way 32830393, 99.7 m, two lanes, crosses the median where the CN tracks meet. Whether it is at grade or on fill is not published.

**17 Street, north end.** Way 1092932398, 139.5 m, two lanes, runs from the north end of the north deck toward Hayter Road NW. There is an MSE wall at the north abutment of B133 (City information boards). The wall's height and length are not published.

**Rail.** The Camrose Subdivision runs north to the Clover Bar yard and R318 (way 23426667) and south for 1.6 km (way 1337644652). The south way is tagged `layer=1` without a bridge tag. That is a mapper tag. Brettville Junction curves east north of its bridge (way 23426679). Grades are not published.

**Yellowhead Trail under the decks.** These are the roads under the structures. Each carriageway is listed separately:

- Eastbound under the south 17 Street deck: way 1287404869, four lanes, width tag 14.8. The City drawing shows a shoulder, four lanes and a shoulder, with one lane dimensioned 3.7 m.
- Eastbound under the south rail bridge: way 478369255, three lanes, width tag 11.1.
- Westbound under the north 17 Street deck: way 1340863041, tagged two lanes. The City drawing of B133 shows a shoulder, three through lanes and a shoulder in the middle span, and a one-lane ramp with shoulders in the north span. OpenStreetMap says two lanes and the City drawing shows three. Both are given.
- Westbound under both north rail bridges: way 61430196, three lanes. Ramp 478369253 (H50) also passes under both rail bridges and the north 17 Street deck. R317 and R318 also list way 61430196 as their approach.

## Deck

**Elevation.** Not published above sea level, and no vertical datum is published, for any of the five. The export has a field DECK_HEIGHT: 7.3 m for 76653-1, 7.6 m for 76654-1, 7.0 m for 76655-1, and blank for the other two. The export does not define it. It is not a deck elevation and is not used as a height here.

**Height above the road underneath.** Not published. The clearances above are clearances, not deck heights.

**Thickness.** Not published.

**Width.** 17 Street north deck (76653-1): total clear roadway 15.2 m, gross deck width 16.2 m. South deck (76654-1): total clear roadway 15.2 m, gross deck width 16.5 m. Rail bridge 76655-1: clear roadway 4.9 m, gross deck width 6.1 m. Rail bridges 82181-1 and 73798-1: clear roadway 4.0 m and 3.7 m, no gross deck width (Alberta export). For a rail bridge the export does not say what the clear roadway measures.

**Lanes.** Two lanes on each 17 Street deck, one in each direction, 60 km/h, lit (OpenStreetMap). The export gives no lane count. Lane widths and shoulder widths on the decks are not published. The two figures 15.2 m and two lanes are both published. They were not reconciled.

**Sidewalk or path.** None recorded (see Bridge).

**Crossfall and longitudinal grade.** Not published. The export's structure grade field is blank for all five.

**Replacement decks.** The City gives no span, width, lane or girder figure for B533 and B534.

## Which Alberta structures are Y82, and why

The export coordinates of all five are within 2 m of the points in the Alberta structures layer. Each is within 5 m of the OpenStreetMap bridge way it is listed against (0.3 m to 5.0 m). Each crossing point is in `geometry.json` under `crossings`.

- 76653-1 is at 53.57014, -113.36294, on the north 17 Street deck. The export locates it over `16:17 L1 19.452`. 82181-1 and 73798-1 share that location, and both are over the westbound lanes, so L1 is westbound.
- 76654-1 is at 53.56892, -113.36392, on the south 17 Street deck. The export locates it over `16:17 R1 19.438`. 76655-1 shares that location, so R1 is eastbound. The City's crossover map labels B142 as the South 17 St Bridge and B133 as the North.
- 76655-1 is at 53.56909, -113.36441, on rail way 37844435 over the eastbound lanes.
- 82181-1 is at 53.57047, -113.36390, on rail way 23426680 (Brettville Junction).
- 73798-1 is at 53.57055, -113.36452, on rail way 23426674 (Camrose Subdivision), 42 m west of 82181-1.

No other bridge row is within 600 m. The three sign structures in the box (76652-15, -16, -23, 2016) belong to H50's file. No BIM inspection PDF is published for any of the five (HTTP 404).

## Still missing

- Deck elevation above sea level and its datum, for all five. Soffit elevations.
- Height from each deck to the road underneath. What the export's DECK_HEIGHT field measures.
- Girder depth and deck thickness, for all five. What span type RB means for the two road decks.
- The number of columns in each pier, pier heights, and pile-cap sizes.
- Lane, shoulder and barrier widths on the 17 Street decks, inside the 15.2 m clear roadway.
- Crossfall and longitudinal grade on every deck.
- Where 17 Street meets grade at each end, and between the decks. Gradient and elevation change of each approach. The height and length of the MSE wall at the north abutment of B133.
- The westbound lane count under B133. OpenStreetMap says two and the City drawing shows three.
- Which westbound rail bridge had its span replaced in November 2014, and what that span is.
- Whether anything of B142 still stood on 14 December 2026.
- Any dimension of the replacement decks B533 and B534.
- An openly licensed photograph of any of the five structures. A street view of the north deck and the two north rail bridges. The Mapillary frames cover the eastbound side only, from 2018.
