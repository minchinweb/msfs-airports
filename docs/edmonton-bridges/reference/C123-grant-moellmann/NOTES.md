# C123 Grant Moellmann Bridge — modeling brief

Wayne Gretzky Drive (formerly Capilano Drive) crosses over the Capital Line LRT, a CN track and the LRT Shared Pathway on two single-span steel girder bridges, one for each direction. They opened in 1995 (Alberta export). Alberta files them as 81772-1, "CAPILANO/CNR (B270)", and 81772-2, "CAPILANO/CNR (B271)". The export location is "CAPILANO DRIVE OVER CNR AND LRT AT EDMONTON". B270 and B271 are the City of Edmonton structure numbers. Centre used by the project: 53.5754, -113.4530. The name "Grant Moellmann Bridge" comes from the OSM `bridge:name` tag only. No other source for the name was found.

Directions of travel:

- Wayne Gretzky Drive runs roughly north and south here, just south of the Yellowhead Trail.
- 81772-1 (visual identifier N) carries the northbound lanes: OSM 22976090, three lanes, nodes south to north.
- 81772-2 (visual identifier S) carries the southbound lanes: OSM 37041851, three lanes, nodes north to south.
- 1079919877 is a footway on the west side of the southbound deck.
- The tracks and the path underneath run roughly east-north-east to west-south-west.

This is not:

- Y72, the Yellowhead / Wayne Gretzky Drive interchange (53.578, -113.450), just to the north.
- C122 112 Avenue, 1.4 km south.
- Alberta 77979-1 "SANTA ROSA (B164)" on Highway 16, 424 m away.
- The Alberta rows 82246-4 and 82246-5, PROPOSED sign tubes. They are not modelled.

## Bridge

**Type.** Span type WG for both (export): welded steel girders, which "may be 'I' girders or 'box' girders" (Alberta Bridge Load Evaluation Manual v1.1, 2016). WEATHERING_STEEL is blank. The girder form and count are not published.

**Span.** One span each, 51.4 m (export). Nominal length 51.4 m. There are no piers; the pier fields are blank.

**Skew.** -48° for both (export).

**Girder depth.** Not published.

**Abutments.** Pile foundation, steel (export). Their height and facing are not published.

**Clearance.** THEOR_VCL_UNDER_STRUCTURE is 7 m for both (export): a theoretical vertical clearance under the structure. Measured clearance is blank. This is a clearance, not a deck elevation.

**Rehabilitation.** None found. Earliest substructure and superstructure dates are 1995. The wearing surface is polymer-modified asphalt (export).

**Condition.**
- 81772-1: condition 55.6, sufficiency 57.5, estimated replacement year 2047.
- 81772-2: condition 66.7, sufficiency 62.0, estimated replacement year 2063.
- Both last inspected 10 July 2024. Replacement cost $5.93 million each. Load ratings 28, 49 and 62 t.

## Approaches

No source gives an approach grade or where Gretzky Drive meets grade. In `geometry.json` each approach follows the road to the first node at or past 400 m. That is a chosen cut, not a grade point.

- **South.** Northbound arrives on 1104489858 (kept 418 m of 540 m; tagged sidewalk=both). Southbound leaves on 470933317, 1276324435 and 1276324434 (cut).
- **North.** Northbound leaves on 61235459 (303.7 m) and 755541391, towards the Yellowhead (Y72). Southbound arrives on 112517206 (389.8 m) and 472605048 (cut).
- `street/mly-223325729231846.jpg` (2018, 25 m south of the deck) shows a grass median between the two approach carriageways and the road rising to the decks.
- The footway continues as 1079919876 to the south and 1524794249 to the north. They are not kept.

**Under the deck** (`under` in `geometry.json`, each kept 250 m or more either side of the crossing):

- 22976101 and 424294533: the two Capital Line LRT tracks (light rail, overhead contact line, 600 V, 70 km/h, Edmonton Transit Service).
- 37833415: a CN track tagged railway=disused (operator Canadian National Railway). Alberta lists the structure as over "RAILWAY CNR ,RAILWAY LRT". Whether the CN track is still used is not settled by these sources.
- 265955560: the LRT Shared Pathway, a lit asphalt cycleway, width 3 m (mapper tag).
- Along the northbound deck (52.6 m mapped, from its south end) they cross at 21.1 m (LRT), 28.2 m (LRT), 38.7 m (CN) and 45.3 m (path).
- Along the southbound deck (57.7 m mapped, from its north end) they cross at 10.2 m (path), 16.9 m (CN), 27.8 m (LRT) and 35.2 m (LRT).
- No other railway way lies within 60 m of the bridge outline.

## Deck

**Elevation.** No deck elevation above sea level and no datum are published. DECK_HEIGHT is blank and ELEVATION_LEVEL is 1 (export).

**Height above the tracks.** Not published, apart from the 7 m theoretical clearance. Nothing is added to it to get a deck height.

**Thickness.** Not published. Deck material PCONC (export).

**Width.**
- 81772-1 (northbound): clear roadway 13.1 m, gross deck width 16.6 m.
- 81772-2 (southbound): clear roadway 13.1 m, gross deck width 18.1 m. The extra 1.5 m of gross width is on the deck that carries the footway. No source says the footway is the reason.
- Sidewalk widths are blank.
- The mapped deck lines are 16.5 m apart. That is less than half the two gross widths added together (17.35 m), so the OSM lines are not true deck centrelines. Whether there is a gap between the two decks is not published.

**Lanes.** Three lanes each way, 60 km/h (OSM). Lane widths are not published.

**Sidewalk.** One footway, on the west side of the southbound deck (OSM 1079919877; the southbound way is tagged `sidewalk:right=separate`, the northbound `sidewalk:both=no`). The Mapillary frames show it enclosed by a hooped fence over the walkway. The fence height is not published.

**Barriers.** Concrete parapets on both decks (Mapillary frames).

**Crossfall and grade.** Not published.

**Outline.** OSM maps one man_made=bridge area (1104489861, bridge:structure=beam) around both decks and the footway. It is a mapper outline.

## Which Alberta structures are C123, and why

- The 81772-1 point is 1.0 m from 22976090 and 24.8 m from 37041851.
- The 81772-2 point is 0.0 m from 37041851 and 15.9 m from 22976090.
- The visual identifiers N and S match the northbound and southbound ways. The CNR and LRT crossing matches the tracks under the outline.

## Still missing

- Deck elevations above sea level and their datum, for both decks. Measured clearance over the tracks.
- Girder type (I or box), number and depth. Bearing positions.
- Abutment heights and wall facing. Approach grades and where they meet grade.
- Whether there is a gap between the two decks, and its width.
- Footway width and the walkway fence form and height. Parapet height. Lane widths. Crossfall.
- Whether the CN track underneath is in use.
- Who the bridge is named for, and a source for the name other than OSM.
- An openly licensed photograph. None was found.
