# R312 Capilano Bridge — sources

Photos in `photos\` are openly licensed (CC BY-SA 4.0). Both are 1,920 px Wikimedia thumbnails; the full-size originals were not fetched. Files that were not openly licensed are listed under "Not downloaded" with the URL only.

Street-level frames are in `street\`, with their own `street\SOURCES.md` (Mapillary, licence unconfirmed).

## Measurements

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-14 | 76741-1 "CAPILANO BRIDGE ( B112 )", in service 1969. Span type WG. Five spans 45.7, 61, 76.2, 61, 45.7 m. Nominal length 289.6 m, theoretical length 311.2 m. Clear roadway 21.9 m, gross deck width 29.3 m. Concrete pier caps and shafts, shaft type blank. Abutments on steel piles. Deck PCONC. Wearing surface polymer-modified ACP. DECK_HEIGHT 20.7 (unit and datum not stated). ELEVATION_LEVEL 1. Skew, clearances, sidewalk widths and grade blank. Load ratings 28, 49, 62 t. Condition 33.3, sufficiency 44.6, last inspection 13 September 2025, replacement 2029, $62.67 million. Every column is in `geometry.json`. | Government of Alberta open data. |
| [Alberta Bridge Load Evaluation Manual v1.1, December 2016 (PDF)](https://open.alberta.ca/dataset/a4e612a5-33e7-470e-920e-6f2303e8af7c/resource/d3201fdd-4232-4931-9470-ad458e6225a5/download/2016-bridge-load-evaluation-manual-version-1.1-december-2016.pdf) | Span-type codes: RG, RB and WG are riveted girders, rolled beams and welded girders; welded girders "may be 'I' girders or 'box' girders". | Government of Alberta. Text used. |
| [ISL Engineering, "Capilano Bridge Rehabilitation (Edmonton)" (archived 13 July 2011)](https://web.archive.org/web/20110713062359/http://www.islengineering.com/index.php?option=com_content&view=article&id=117%3Acapilano-bridge-rehabilitation&catid=54%3Atransportation&Itemid=97) | Assessment 2000. Full deck replacement chosen. Design from 2002. 290 m long, six lanes, 65,000 vpd, "a sidewalk/bikeway". Four lanes kept open 6 AM to 8 PM. 27 concrete pours. Precast prestressed deck panels used as formwork and as part of the finished deck. Ducting for a future anti-icing system. Completed fall 2004, $7.2 million. | Consultant's project page. Text used. Its photographs were not saved. Wikipedia cites the live page. |
| [Wikipedia, Capilano Bridge (Edmonton)](https://en.wikipedia.org/wiki/Capilano_Bridge_(Edmonton)) | Six lanes, 1969, named for the Capilano Freeway, opened by Mayor Ivor Dent. Total length 290 m (no source in the article). Capilano and Forest Heights to the south, Virginia Park and Highlands to the north. Sidewalk closure of June 2021 cited to a CTV story about a footbridge (see below). | CC BY-SA. Text only. |
| [Structurae, Capilano Bridge](https://structurae.net/en/structures/capilano-bridge) | Box girder bridge, steel-reinforced concrete composite, five spans, total length 311.3 m, reinforced concrete deck, steel girders and cross beams, completed 1969. No sources or images shown. | Structurae. Text used. |
| [CTV News, 9 June 2021](https://www.ctvnews.ca/edmonton/article/city-capilano-residents-at-odds-over-footbridge-closure/) | Footbridge closure. Wikipedia attaches it to this bridge's sidewalk. The headline is about a footbridge, so it may concern R313. Not used for R312. | News. |
| [City of Edmonton, Capilano Bridge Trail (Southwest) Repair (archived)](https://web.archive.org/web/20210722195605/https://www.edmonton.ca/city-run-projects-plans/parks-recreation/current-projects/capilano-bridge-trail-southwest-repair) and [engaged.edmonton.ca/capilanobridgetrail](https://engaged.edmonton.ca/capilanobridgetrail) | About 100 m of riverside trail repair about 250 m west of the bridge, planned 2022. Not bridge work. | City of Edmonton. Search summary only; the page was not read in full. |
| `docs/edmonton-bridges/bridge-geometry.json` and the OpenStreetMap API, read 2026-12-14 | The two carriageways, the west cycleway, the outline, the approaches and the river and trails underneath. No elevations. | ODbL. Geometry only; see `geometry.json`. |

No City of Edmonton project page for a rehabilitation of B112 after 2004 was found. No Alberta inspection form exists for 76741-1 (`planningtools/Inspections/76741-1.pdf` returns 404). No engineering paper on the 1969 design was found.

## Photos saved

| File | Shows | Source | Licence |
| --- | --- | --- | --- |
| `east-elevation-piers-2014.jpg` | From the north-east bank, 3 September 2014, looking south along the east side. The north abutment wall at right, the tall cream concrete fascia with vertical joints, red-painted steel and bearings under the deck, the two piers nearest the north bank (rectangular concrete shafts, joined by a low wall at the far pier), the river, the light standards, the west railing on the far side and northbound traffic. 1,920 px thumbnail. | [Commons, Ian Stumpf](https://commons.wikimedia.org/wiki/File:Capilano_Bridge.JPG) | CC BY-SA 4.0 |
| `north-approach-from-northeast-2022.jpg` | From high ground north-east of the bridge, 6 April 2022, looking south. The north approach curving down to the deck, the deck going into the trees towards the river, and the golf course at left. The piers are not visible. 1,920 px thumbnail. | [Commons, Kmw2700](https://commons.wikimedia.org/wiki/File:Capilano_Bridge_-_Wayne_Gretzky_Drive_-_Edmonton,_Canada_(2022).jpg) | CC BY-SA 4.0 |

## Not downloaded

- [Wayne Gretzky Drive.jpg](https://commons.wikimedia.org/wiki/File:Wayne_Gretzky_Drive.jpg), CC BY-SA 3.0. A 183 px road sign north of the bridge. Not useful.
- ISL Engineering project photographs (five, on the archived page). No open licence stated.
- No openly licensed photograph of the south piers, the full side elevation, or the underside was found on Commons (category "Capilano Bridge (Edmonton)" holds only the two files above).
