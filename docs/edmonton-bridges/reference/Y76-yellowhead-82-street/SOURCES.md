# Y76 Yellowhead / 82 Street: sources

Street-level photos from Mapillary are in `street/`. See `street/SOURCES.md` for their licence note and the image list.

## Measurements

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), retrieved 2026-11-23 | **STRU_ID 41170**, file 79739, structure 1, "82 STREET OVER YELLOWHEAD TRAIL AT EDMONTON", name 82 STREET - YELLOWHEAD TRAIL ( B224 ). MAJOR BRIDGE, in service, first in service 1988. Located over Highway 16, control section 17, L1 km 12.425 and R1 km 12.429. One span, 34.2 m. Nominal length 34.2, max span 34.2. Theoretical vertical clearance under 5.2 m, theoretical horizontal clearance under 5.2 m. Measured clearances blank. Total clear roadway 24.1 (range "> 10 m"). Gross deck width 84 (no unit in the export). Wear surface concrete, class B. Deck precast concrete. Span-type code CXP (not labelled). Sufficiency 50.2, condition 72.2, last inspection 5 July 2024. Estimated AADTS 44,300 (2014). Owned and managed by the City of Edmonton. Longitude -113.467305, latitude 53.582152. Pier, abutment, skew, theoretical length and sidewalk fields blank. | Same file. Text and numbers used. Licence terms of this file not checked in this pass. |
| Same file, STRU_ID 41690 | CNR/82 ST (B095), CNR over 82 Street, 53.583615, -113.467296, four spans, nominal 42.6. About 165 m north of the Y76 point. **Not this structure.** Used only to tell the two apart. | Same. |
| Same file, STRU_ID 2086649, 2086650, 2086652, 2086654 | PROPOSED sign and tube structures around the interchange. Not built. **Not used.** | Same. |
| [Wikipedia, Yellowhead Trail](https://en.wikipedia.org/wiki/Yellowhead_Trail) | "interchanges opening at 82 Street in 1988". The article lists 82 Street among the Edmonton interchanges. | CC BY-SA. Text only. Its own sources were not checked. |
| [City of Edmonton, Yellowhead Trail Freeway Conversion](https://www.edmonton.ca/projects_plans/roads/yellowhead-trail-freeway-conversion) | Lists interchanges at 156 Street, St. Albert Trail, 97 Street, 82 Street, Fort Rd and Wayne Gretzky Drive, 50 Street and Victoria Trail within the conversion limits. Notes a recommended overpass at 66 Street. No geometry or deck data for 82 Street. | City of Edmonton. Text used. |
| `docs/edmonton-bridges/bridge-geometry.json`, Y76 object, retrieved 2026-10-14 | **Not used for geometry.** Centred on the estimate 53.578, -113.462. Its bridge ways are Capital Line light rail and a disused rail yard about 1.3 km south-south-east of the record. It does not describe this crossing. | Cache, not edited. |
| OpenStreetMap, live map call, retrieved 2026-11-23 | Plan geometry, tags, and the lanes, layer, tunnel and maxheight tags listed in geometry.json. bbox -113.4823, 53.5722, -113.4523, 53.5922, centred on the record point. Not clipped. 46,765 nodes and 8,361 ways in the box. Used because the cached object was thin and wrong for this crossing. | ODbL. Geometry and tags only. Mapper tags are not published heights. |

No Government of Alberta bridge sheet with a deck elevation or a navigation clearance was found. The Alberta record gives only theoretical clearances.

## Photos

Two openly licensed Wikimedia Commons images were saved. Both are 1,920 px wide thumbnails. Neither shows the elevation, the piers, or the underside of this structure.

| File | Shows | Source | Licence |
| --- | --- | --- | --- |
| `photos/ets-route10-coliseum-82-st-sb.jpg` | Edmonton Transit bus 4469 on route 10 "Coliseum", on the 82 Street southbound carriageway. The uploader's description says it is crossing Yellowhead Trail. At the far left a concrete overpass with traffic beneath is visible. From the frame alone it cannot be confirmed that the bus is on this deck or that the overpass at left is this structure. 1,920 px thumbnail. | [Commons, Vanstrat, 5 October 2020](https://commons.wikimedia.org/wiki/File:ETS_Bus_Route_10_Coliseum.jpg) | CC BY-SA 4.0 |
| `photos/ets-route10-belvedere-82-st-nb.jpg` | Edmonton Transit bus 7130 on route 10 "Belvedere", on the 82 Street northbound carriageway at a signalised junction. The uploader's description says it is crossing Yellowhead Trail. A concrete wall is at the right. This shows the junction and the approach, not the deck. 1,920 px thumbnail. | [Commons, Vanstrat, 5 October 2020](https://commons.wikimedia.org/wiki/File:ETS_Bus_Route_10_Belvedere.jpg) | CC BY-SA 4.0 |

Same photographer and day. Both are kept because they show different carriageways.

## Not downloaded

Openly licensed, or useful only for context. Not this structure, or not confirmed as this structure:

- [Yellowhead Highway (E town), Highway 16 near 97 Street overpass](https://commons.wikimedia.org/wiki/File:Yellowhead_Highway_(E_town)_(11343119934).jpg), 13 October 2012, CC BY-SA 2.0. The description says 97 Street. That is Y75.
- [IMGP5724, 17 Street NW to Hayter Road and Yellowhead Trail](https://commons.wikimedia.org/wiki/File:IMGP5724_(37979990621).jpg), 24 September 2017, CC BY-SA 2.0. The description names 17 Street and Clover Bar. Not 82 Street.
- [IMGP2884](https://commons.wikimedia.org/wiki/File:IMGP2884_(11343125164).jpg), 13 October 2012, CC BY-SA 2.0. The description gives only the file name. The subject is not identified.
- [Anthony Henday Dr at Yellowhead Trail, Strathcona County](https://commons.wikimedia.org/wiki/File:Anthony_Henday_Dr_at_Yellowhead_Trail,_Strathcona_County.jpg), 6 October 2016, CC BY-SA 2.0. Strathcona County, east of the city. Not this structure. Henday Yellowhead 1 and 2 are the same interchange.
- [Yellowhead Trail Map](https://commons.wikimedia.org/wiki/File:Yellowhead_Trail_Map.png), 23 October 2016, CC BY-SA 4.0. Map drawn from OpenStreetMap. Not a structure photograph.
- [Edmonton (26827908070)](https://commons.wikimedia.org/wiki/File:Edmonton_(26827908070).jpg), CC BY 2.0. A general view, listed under Yellowhead Trail. Not viewed in this pass.

Commons searches for "82 Street Edmonton", "82 St Edmonton Yellowhead", and "Yellowhead Trail underpass Edmonton" returned no elevation, pier, or underside view of this structure.

## Added 2026-12-21

- 2018 LiDAR (NRCan HRDEM 1 m) and the City of Edmonton 2019 aerial, fetched with `fetch-site-data.py Y76`. The clips are gitignored. Used for levels, the trench walls and the slab edges.
