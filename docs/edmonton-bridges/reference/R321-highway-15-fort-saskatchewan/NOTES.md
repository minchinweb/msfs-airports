# R321 Highway 15 North Saskatchewan River bridges, Fort Saskatchewan — modeling brief

Two road bridges and one path bridge carry Highway 15 over the North Saskatchewan River at the north-west edge of Fort Saskatchewan. The Alberta file for all three is 74452, structure name "FORT SASK" (Alberta export, `alberta-74452.json`). Centre: 53.7065, -113.235. The bridges are outside Edmonton, so the City 2019 aerial is blank here. The 2018 LiDAR covers the site, but it predates the 2022 deck.

Written inline, without a research subagent, in a session short on usage. The sources are the Alberta export and the live OSM API (see SOURCES.md). Web research was kept to a minimum. Unknowns are marked.

## Which deck is which

The bridges run NW–SE, bearing 313° north-westbound. Below, "s" is metres from the SE (Fort Saskatchewan) end, and "t" is metres to the SW of the old deck's centreline (way 174950733).

| Alberta | Visual id | Built | Carries | OSM way | Position |
|---|---|---|---|---|---|
| 74452-1 | W | 1957 | Hwy 15 north-westbound, 2 lanes (`15:04 L1`) | 174950733 (oneway, SE→NW) | t = 0; outline 1431472292 is ±5.5 m |
| 74452-2 | E | 2022 | Hwy 15 south-eastbound, 2 lanes (`15:04 R1`) | 685010204 (oneway, NW→SE) | t = 24 to 30 (the way drifts); outline 1431472293 is t 17–37 |
| 74452-3 | PED | 2023 | Path, Trans Canada Trail | 1187907637 | t = 21 to 26; s 31 to 313 |

- The Alberta points for -2 and -3 fall at t = 29, at the NW end of the new deck.
- The new deck lies SW of the old one, although Alberta's visual identifier for it is "E". The bridges run NW–SE, so "E" and "W" are a weak label here; this brief goes by the OSM ways.
- The two mapped centrelines are 24–30 m apart. That is centreline spacing, not a gap, and the drift (way 685010204 goes from t 23.6 to 29.8) is mapping error or a slight splay. Not resolved.

## 74452-1, the 1957 bridge (W)

- Spans: 8. The export lists only the first five: 18.3, 48.8, 48.8, 61 and 61 m. Nominal length 353.8 m. The five listed spans total 238.0 m, leaving 115.9 m for spans 6–8, which is exactly 48.8 + 48.8 + 18.3. **Inferred** layout, symmetric: 18.3 / 48.8 / 48.8 / 61 / 61 / 48.8 / 48.8 / 18.3. Not published in this form.
- Span types: DT and RB. These codes are not defined in any source read here. Read as **deck truss** (DT) for the long spans and **rolled beam** (RB) for the 18.3 m end spans. That reading is an assumption.
- Clear roadway 9.8 m; gross deck width 11.3 m. Deck height **23.2 m** (DECK_HEIGHT; the datum is not stated, presumably above the river bed or water).
- Cost code W, "WIDENED", total build cost $3,639,000. When it was widened is not given.
- Concrete pier caps and shafts; steel pile abutment foundations. Concrete deck wearing surface (high density, silane).
- Condition 27.8, sufficiency 32.9, estimated replacement **2027**. Last inspected 12 November 2025. Still in service as of the export (read 2026-12-14).
- Located over "LOCAL ROAD, NORTH SASKATCHEWAN RIVER".

## 74452-2, the 2022 bridge (E)

- Spans: 5, of 47, 59, 70, 95 and 66 m. Nominal length 337 m. Span type WG (welded steel girders). Weathering steel: Y. Precast concrete deck.
- Span order: the path's spans (below) line up with these piers only if both lists start at the SE end. So span 1 (47 m) is at the SE (Fort Saskatchewan) end, and the 95 m span is the main river span, 271 m from that end.
- Clear roadway 13.2 m (L1 6.5 + R1 6.7); gross deck width 14.15 m.
- Concrete pier caps and shafts; pier shaft type RECTANGLE. Pile footing abutments.
- Substructure from 17 March 2020, superstructure 11 September 2022, status date 7 December 2022.
- Located over "LOCAL ROAD, NORTH SASKATCHEWAN RIVER, TRAIL-PED Trans Canada Trail - East Abutment".
- Girder depth and count: not published. Deck elevation: not published (DECK_HEIGHT blank).

## 74452-3, the path (PED)

- Spans: 5, of 10.1, 58.6, 70, 95 and 43.6 m. Nominal length 277.3 m. WG, weathering steel. Precast concrete deck. Clear width 4.2 m. Rectangular concrete pier shafts.
- Its 70 and 95 m spans equal the road deck's spans 3 and 4. Lined up there, the path's piers fall at s = 47.4, 106, 176 and 271. That is within 0.4 m of the road deck's piers at 47, 106, 176 and 271. The path then runs from s ≈ 37.3 to s ≈ 314.6, which is close to the mapped path way's s 31 to 313. So the path shares the road deck's piers and stops short of both abutments, inside the first and last road spans.
- **Inferred**: the path deck hangs under, or sits beside and below, the 2022 deck, as at R319. Its exact place in the cross-section is not published. The OSM path way is mapped 3–5 m to the NE of the road way, on the side facing the old bridge.

## Elevations

`elevation/profiles.csv` (2018 LiDAR, 25 m steps; the 2018 survey predates the 2022 deck and the 2023 path):

- Old deck (DSM along 174950733): 619.97 m at the SE end, rising to a 620.84 m crest near mid-river, then 620.04 m at the NW end. A gentle crest vertical curve.
- Water surface (DTM under the decks): 599.9 to 600.1 m. Deck top to water is about 20.9 m. Alberta's DECK_HEIGHT of 23.2 m is likely measured to the river bed; this is not confirmed.
- Ground at the ends of the path way: 607.6 m at the SE end and about 605 to 607 m at the NW end, about 13 m below the road.
- The new deck is **assumed** to follow the old deck's grade. No published elevation or photo has been checked.
- The path is **assumed** to run straight between the ground heights at its two ends, the same rule used at R319.

The path is "underneath the new highway bridge" (Global News, 2019) and "an architectural underslung pedestrian bridge" (Canadian Consulting Engineer). Wikipedia (Alberta Highway 15) gives the openings: the new bridge in October 2022 and the path in July 2023. How the path hangs (hanger length, or brackets on the piers) is not published.

## Not this bridge

- The Vegreville Subdivision railway bridge, way 37837448 (layer 2, 53.7105, -113.2425). It is NW of the river crossing.
- The small cycleway and footway bridges along 99 Avenue (27239917, 31881864, 31882207, 1341498934, 1528841306) and 27239965, the trail bridge at 53.7059, -113.2326.
- R322, the CN Vegreville Subdivision river bridge west of Scotford (53.761, -113.171).
