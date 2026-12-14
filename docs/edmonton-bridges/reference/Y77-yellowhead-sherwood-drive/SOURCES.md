# Y77 Highway 16 / Sherwood Drive — sources

No openly licensed photograph of the Y77 structure was found, so `photos\` is empty. The Mapillary frames in `street\` are the only views of the structure.

## Measurements and status

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), file 76647 | Read 2026-12-14. 76647-1, IN SERVICE major bridge, 2016: span type NU, two spans of 40.85 m, nominal length 81.7 m, total clear roadway 27.9 m, theoretical vertical and horizontal clearance under 5.9 m, concrete pier cap and shaft, PCONC deck, wearing surface "ACPHRM W PROTECTION BOARD", located on Sherwood Drive R1 and L1 km 0.444, over Highway 16 L1 km 4.949 and R1 km 5.031, last inspection 2 October 2026, coordinates. Skew, gross deck width, L1 and R1 clear roadway, sidewalk widths, DECK_HEIGHT, ELEVATION_LEVEL, structure grade, pier shaft type, abutment foundation and the weathering-steel flag are blank. 76647-2 is PROPOSED (2009, never built). Structures 3 to 10 are 2016 sign structures. No REMOVED row. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data. Text used. |
| [Alberta geospatial structures layer, MapServer/1](https://geospatial.alberta.ca/mimas/rest/services/transportation/structures/MapServer/1) | Point for 76647-1, 1.3 m from the export point. No other bridge within the queried box (-113.31 to -113.28, 53.565 to 53.576); the other points there are sign structures and two 1990 culverts (85348, 85349). Queried 2026-12-14. | Government of Alberta. |
| Alberta BIM inspection PDFs, `https://www.transportation.alberta.ca/planningtools/Inspections/<file>-<structure>.pdf` | HTTP 404 for 76647-1, 76647-01, 76647 and 76647-2 on 2026-12-14. | Not available. |
| [Tromposch, Lewis and MacLaggan, "Northeast Anthony Henday Drive / Yellowhead Trail System Interchange", IABSE Symposium Vancouver 2017, DOI 10.2749/vancouver.2017.0487](https://structurae.net/en/literature/conference-paper/northeast-anthony-henday-drive-yellowhead-trail-system-interchange) | Abstract only, as read for the Y76 brief: the northeast Henday opened to traffic on 1 October 2016. Sherwood Drive is not named. | Structurae abstract. Full paper not read. |
| [Sherwood Ford community blog, 1 June 2016, "Road construction route"](https://sherwoodford.ca/community/road-construction-route-sherwood-ford/amp) | "Yellowhead Trail westbound to Broadmoor southbound access will be detoured to the new Sherwood Drive Interchange." Shows the interchange was in use by June 2016. | A car dealer's blog. Secondary. Text quoted only. |
| [Wikipedia, Yellowhead Trail](https://en.wikipedia.org/wiki/Yellowhead_Trail), junction list | Sherwood Drive / Range Road 232, km 28.6, exit 403, interchange. No citation on the row. No opening date. | CC BY-SA. Text only. |
| [CTV Edmonton, "Major changes coming to northeast leg of Anthony Henday Drive"](https://www.ctvnews.ca/edmonton/major-changes-coming-to-northeast-leg-of-anthony-henday-drive-1.2409276) | A search summary said the article announced the Sherwood Drive interchange opening "this weekend". The fetched page (2026-12-14) held no article text. Not used. | News article. Not readable. |
| `docs/edmonton-bridges/bridge-geometry.json`, Y77 object, and the OpenStreetMap API 0.6, read 2026-12-14 | Decks, approaches, the ramps, the Highway 16 carriageways under the deck, the Edmonton city-limit way 698763001. The object's 13 ways match the live API. No elevations. | ODbL. Geometry only; see `geometry.json`. |

Searched with no Y77 result: City of Edmonton and Strathcona County project pages (the County's "North of Yellowhead road upgrades" and Range Road 231 rail overpass pages are other sites), HistoricPlaces.ca, Structurae (structures), Edmonton City as Museum Project, Wikimedia Commons (text search for Sherwood Drive, Yellowhead, AB16 and 33 Street NE; a 3 km geosearch). Openverse was not searched. There is no water under Y77, so river gauges do not apply.

## Photos saved

None. No openly licensed photograph showing the Y77 structure was found. A Wikimedia Commons geosearch found no file within 1.5 km. Within 3 km it found only:

- [IMGP7557](https://commons.wikimedia.org/wiki/File:IMGP7557_(15828574720).jpg) and [IMGP7560](https://commons.wikimedia.org/wiki/File:IMGP7560_(15828570890).jpg), KMW2700, 2014, CC BY-SA 2.0, 1.86 km away: 17 Street NE at the CN Clover Bar yard. Not Y77.
- "Edmonton From Sherwood Park - panoramio" and "Bird's Reflection - panoramio", 2.4 to 2.6 km away. Not Y77.

[AB216nRoad-Exit54-TCH16ew (33671887832)](https://commons.wikimedia.org/wiki/File:AB216nRoad-Exit54-TCH16ew_(33671887832).jpg) (formulanone, CC BY-SA 2.0) came up for "Sherwood Drive Yellowhead". It is on Anthony Henday Drive at exit 54 (H50), with a sign naming Sherwood Dr. No Y77 structure is in the frame.

## Not downloaded

None found that are not openly licensed.

## Street photos (Mapillary)

4 street-level images in `street/`, list and licence note in `street/SOURCES.md`. Gathered 2026-12-14. Two show the structure: `mly-759914002142441.jpg` (the east face, the median pier and the north abutment) and `mly-2112422332428409.jpg` (from under the deck). Mapillary images are user photos, not necessarily taken of this structure's finished state.
