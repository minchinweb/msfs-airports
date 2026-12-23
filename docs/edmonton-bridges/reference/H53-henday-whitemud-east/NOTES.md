# H53 Henday / Whitemud Drive east: modelling brief

Whitemud Drive crosses the southeast Anthony Henday (Highway 216) on two separate 1997 decks at the east edge of Edmonton. West of the Henday, Whitemud carries the Highway 14 concurrency; east of it, the road is Highway 628. Centre used by the project: 53.4829, -113.3428. Written inline on 2026-12-15 from the Alberta export, OSM, the 2018 LiDAR and the 2019 aerial. No photos were gathered (no Mapillary token on this machine).

This is not:

- W343, the Whitemud / 17 Street flyover 1.4 km west (Alberta 85248-1, Whitemud over 17 Street, 2011, and 85046-1, Whitemud over the CNR, 1997). PRIORITY.md places W343 in the same box. It is not modelled yet.
- H54, the Bretona Interchange (Highway 14 / Henday), 3.7 km south.
- Alberta 81157-6, -7 and -8: PROPOSED structures at the same interchange, not built.
- The sign structures 81157-3 and 81157-9 to -20.

## Bridges

From the Alberta Structure-Export.csv (read 2026-12-15). Both structures have the same record:

| | 81157-1 | 81157-2 |
| --- | --- | --- |
| Carries | Whitemud Drive eastbound (628:04 R1) | Whitemud Drive westbound (14:03 L1, 628:04 L1) |
| OSM deck way | 62049895 (south deck) | 62049763 (north deck) |
| Spans | 29 + 37 + 37 + 29 m, nominal 132 m | same |
| Span type | CBC | CBC |
| Deck | precast concrete | precast concrete |
| Clear roadway / gross deck | 16.1 / 17.6 m | 16.1 / 17.6 m |
| Clearance under (theoretical / measured) | 5.5 / 5.5 m | 5.4 / 5.4 m |
| Piers | concrete cap and shaft | concrete cap and shaft |
| Abutments | pile foundation | pile foundation |
| In service | 1997 | 1997 |
| Condition / sufficiency | 55.6 / 57.7 | 50.0 / 44.0 |

- The export does not expand CBC. The girder form, count and depth are not published.
- Skew, pier shaft type and column count are blank.
- **Roads under (LOCATED_OVER):** 216:04 L1 and R1 (the Henday carriageways) and C1-1OL and C1-1OR (collector-distributor roads). On OSM these are 32831065 (Henday southbound, three lanes), 37691471 (Henday northbound, three lanes), 1286992241 (southbound C-D, two lanes, west side) and 1280437752 (northbound C-D, two lanes, east side).
- **Lanes on the decks.** The 2019 aerial shows three lanes with shoulders on each deck. OSM tags the eastbound deck `lanes=1`; the aerial does not support that.

## Heights (2018 LiDAR)

- The road under the decks is at about 722.5 m (DTM). The deck tops are at about 729.8 m at the low (west) end and 731.0 m at the east end (DSM).
- The open span between the abutment fills runs from about lon -113.3436 to -113.3417 on both decks (DTM).

## Aerial

The City's 2019 orthophoto is blank east of the city limit, which runs just east of the northbound C-D road. The east abutments and approaches are therefore checked on the LiDAR only.
