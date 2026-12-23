# C121 Ada Boulevard flyover — modeling brief

Ada Boulevard NW crosses over Wayne Gretzky Drive on this bridge, about 410 m north of the Capilano Bridge (R312). It was built in 1968 (Alberta export). Alberta files it as 76880-1, "ADA BLVD FLYOVER (B114)". B114 is the City of Edmonton structure number. Centre used by the project: 53.5602, -113.4427. Ada Boulevard is the main road into Highlands from the west (CTV News, April 2021).

Directions of travel:

- Ada Boulevard runs roughly east-north-east to west-south-west on the deck, two-way. OSM splits it at node 5194729897 into 27259449 (east part) and 708321745 (west part). Both run east to west.
- 1070500654 is a concrete shared-use path (cycleway, bicycle and foot designated) on the north side. Its nodes run west to east.
- Wayne Gretzky Drive runs underneath, roughly north-west to south-east.

This is not:

- C122 112 Avenue, 390 m north-west, on the same road.
- R312 Capilano Bridge, to the south-east.
- The Alberta row 02428-3, a PROPOSED sign tube labelled "Wayne Gretzky Drive and South of ADA bridge", 98 m away. It is not modelled.
- The pedway area 1424065606 at 53.5600, -113.4464, about 250 m west. It is not C121.

The export's location field reads "LOCAL ROAD OVER ADA BOULEVARD AT EDMONTON". The structure name, OSM and every photograph show Ada Boulevard on top and Gretzky Drive underneath. The location field appears reversed.

## Bridge

**Type.** Span type FR (export). The Alberta Bridge Load Evaluation Manual (v1.1, 2016) lists FR as "steel rigid frame bridges". The pier cap and pier shaft fields are blank, which fits a frame with legs rather than piers.

**Form.** The 2018 Mapillary frames (`street/mly-471554910598049.jpg`, `street/mly-1124368504727098.jpg`, `street/mly-3917133001675536.jpg`) show:
- a steel frame girder across Gretzky Drive, painted green in 2018;
- two inclined steel legs, one on each side of the road, that run from the underside of the girder down to the side slopes;
- the girder continuing past each leg to the ends of the bridge;
- a railing along the top of each fascia.
The leg angle, the leg section and the girder depth are not published.

**Spans.** Three spans: 22.9, 48.8 and 22.9 m (export). Nominal length 94.6 m. These are the metric values of 75, 160 and 75 ft. The export does not define where an FR span starts and ends. No source says that the 48.8 m span is between the leg tops, though the symmetric layout suggests it. THEORETICAL_BRIDGE_LENGTH and skew are blank.

**Abutments.** Spread footing foundation, concrete (export).

**Clearance.** All clearance fields are blank. OSM sets no maxheight on the Gretzky ways under this deck.

**Rehabilitation.** Ada Boulevard closed from 69 Street to 71 Street from 20 April 2021 "for rehab work to the bridge and sidewalks over Wayne Gretzky Drive". Reopening was planned for 30 September 2021 (CTV News, 20 April 2021).
- It reopened "the first weekend of October" 2021. The City "added new asphalt, deck joints, bridge railing, a wider shared-use bike path and a fresh coat of paint" (CTV News, 20 October 2021).
- Residents then "questioned the height of the barrier on the south side". The City installed a temporary railing there until a permanent one was fabricated, and told pedestrians to use only the shared-use path.
- The colour after the 2021 repaint is not published. The Mapillary frames are from 2018 and show the earlier green.
- The export gives the wearing surface as "CONCRETE;HIGH PERFORMANCE". CTV reports new asphalt in 2021. Both are given.

**Condition.** Condition 61.1, sufficiency 66.3. Last inspected 1 August 2024. Estimated replacement year 2052. Replacement cost $5.61 million (export).

## Approaches

No source gives an approach grade or where Ada Boulevard meets grade. In `geometry.json` each approach follows Ada Boulevard to the first node at or past 400 m. That is a chosen cut, not a grade point.

- **East.** 1070500658 (39.7 m), then the short pieces 1271031173 and 1120702495 at 69 Street, then 27266453 and 697833949.
- **West.** 27259451 (222.5 m), 27265772, and 697833950 (cut).
- The legs land on the side slopes of the Gretzky Drive cutting (Mapillary frames). Slope heights are not published.

**Road under the deck** (`under` in `geometry.json`):

- 297774808: Wayne Gretzky Drive southbound, three lanes, 80 km/h, sidewalk=right. It is also the southbound north approach of R312. Kept 258 m of 419.5 m around the crossing.
- 1285921051: Wayne Gretzky Drive northbound, four lanes (through, through, through, slight right), 80 km/h. Kept whole (105 m).
- Measured along the mapped deck (95.5 m, from the east end), the northbound carriageway crosses at 43.6 m and the southbound at 55.4 m.
- A concrete median barrier separates them (Mapillary frames).

## Deck

**Elevation.** No deck elevation above sea level and no datum are published. The export gives DECK_HEIGHT 12.8 with no unit or definition. ELEVATION_LEVEL is 1. Neither is used as an elevation.

**Height above the road.** Not published.

**Thickness.** Not published. Deck material is PCONC (export).

**Width.**
- Clear roadway 8.5 m. Gross deck width 11.3 m (export).
- Sidewalk widths are blank. The 2021 work widened the shared-use path (CTV). Its width is not published.
- The mapped path line is 5 to 6 m north of the road line. That is a mapping spacing, not a width.

**Lanes.** Two-way, one lane each way (not tagged with a count in OSM; the eastern way carries cycleway=shared_lane). 40 km/h (mapper tag). Lane widths are not published.

**Sidewalk or path.** A shared-use path on the north side (OSM 1070500654). The south side has a barrier and, since late 2021, a railing; no south sidewalk is mapped.

**Crossfall and grade.** Not published.

## Which Alberta structure is C121, and why

The export point for 76880-1 is 0.8 m from 708321745, 2.8 m from 27259449 and 6.1 m from the path. The name, the 1968 date and the FR frame (seen in the street frames) match. The nearest other structures in the export are the Highlands pedestrian tunnel 82183-1 (339 m) and 02428-1, which is C122 (385 m).

## Still missing

- Deck elevation above sea level and its datum. Measured clearance over Gretzky Drive. What DECK_HEIGHT 12.8 measures.
- The frame geometry: leg angle, where the legs meet the girder, leg footing positions, girder depth at the knees and at mid-span, and whether the girder is I or box.
- The colour after the 2021 repaint.
- Barrier and railing heights on both sides after 2021. Path width. Lane widths. Crossfall and grade.
- An openly licensed photograph. None was found; the Mapillary frames are the only views.
