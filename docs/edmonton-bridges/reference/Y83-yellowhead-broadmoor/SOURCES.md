# Y83 Yellowhead at Broadmoor — sources

No openly licensed photograph of a Y83 deck was found, so `photos\` is empty. The Mapillary frames in `street\` are the only views of the structures.

## Measurements and status

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), files 76339, 76649, 76648 | Read 2026-12-14. Seven in-service 2016 major bridges: 76339-3, -4, -5, 76649-2, -3, -4 and 76648-7. For each: span count and lengths, span type (WG, NU), nominal length, skew, total clear roadway, theoretical vertical and horizontal clearance under, pier cap and shaft material, deck material, wearing surface, weathering-steel flag, located-on and located-over references, last inspection (11 to 17 September 2026), and coordinates. Gross deck width, DECK_HEIGHT, sidewalk widths, structure grade and pier shaft type are blank in all seven. The same files list the removed 1969 structures (76339-1, -2, 76648-1, 76649-1) and 2016 sign structures. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data. Text used. |
| [Alberta geospatial structures layer, MapServer/1](https://geospatial.alberta.ca/mimas/rest/services/transportation/structures/MapServer/1) | Points for the seven bridges, each 1.3 m from the export coordinates. No other in-service major bridge between -113.340 and -113.305. Queried 2026-12-14. | Government of Alberta. |
| Alberta BIM inspection PDFs, `https://www.transportation.alberta.ca/planningtools/Inspections/<file>-<structure>.pdf` | HTTP 404 for 76339-3, -4, -5, 76649-2, -3, -4 and 76648-7 on 2026-12-14. Also 404 for 76339, 76649 and 76648 with no suffix. | Not available. |
| [Tromposch, Lewis and MacLaggan, "Northeast Anthony Henday Drive / Yellowhead Trail System Interchange", IABSE Symposium Vancouver 2017, pp. 487–495, DOI 10.2749/vancouver.2017.0487](https://structurae.net/en/literature/conference-paper/northeast-anthony-henday-drive-yellowhead-trail-system-interchange) | Abstract only: a P3, opened to traffic on 1 October 2016; the systems interchange needed fourteen bridges. Rail yards, pipelines and an abandoned coal mine constrained the design. Broadmoor is not named, and the abstract does not say whether the fourteen include the Y83 structures. | Structurae abstract. Full paper not read. |
| [Lewis, "Kinked Straight Girders Forming Horizontally Curved Alignments on Northeast Anthony Henday Drive", NSBA 2016 (PDF)](https://www.aisc.org/globalassets/nsba/conference-proceedings/2016/lewis---2016-wsbs-final.pdf) | Found in search. It covers the two H50 flyovers (315 m and 415 m), not Y83. Recorded so its figures are not used here. | Not used. |
| [CTV Edmonton, 5 June 2015, "Major changes coming to northeast leg of Anthony Henday Drive"](https://www.ctvnews.ca/edmonton/article/major-changes-coming-to-northeast-leg-of-anthony-henday-drive) | Only the headline and a photo caption were readable: "work at Broadmoor Boulevard and Yellowhead Trail on the northeast leg of Anthony Henday Drive" (Province of Alberta aerial). A search summary said the old Broadmoor bridge was to be demolished and replaced by three wider bridges; that text was not on the fetched page and is not used. | News article. Caption only. |
| [Wikipedia, Yellowhead Trail](https://en.wikipedia.org/wiki/Yellowhead_Trail), junction list | Broadmoor Boulevard / 17 Street NE, km 27.0, interchange; signed exit 400B eastbound and 400C westbound. Sherwood Drive is exit 403 at km 28.6. No citation on these rows. | CC BY-SA. Text only. |
| [Strathcona County, province-led Highway 16 improvements](https://www.strathcona.ca/transportation-roads/roads/highway-maintenance/highway-16-roadway-improvements/) | 2026 Highway 16 bridge repair at Clover Bar Road / Range Road 231. That is east of Y83, not one of these structures. | Strathcona County. Text used to rule it out. |
| `docs/edmonton-bridges/bridge-geometry.json`, Y83 object, retrieved 2026-10-14, and the OpenStreetMap API 0.6, read 2026-12-14 | Decks, outlines, ramp chains, the roads and tracks under the decks, and the H50 neighbours. The object's 27 ways match the live API node for node. The WR deck, the Broadmoor decks and the path were read live. No elevations. | ODbL. Geometry only; see `geometry.json`. |

Searched with no Y83 result: HistoricPlaces.ca, Structurae (structures), Edmonton City as Museum Project, City of Edmonton project pages, Wikimedia Commons (text search, the category "Anthony Henday Drive and Yellowhead Trail east interchange" and a 1.5 km geosearch), and Openverse. Environment Canada gauge 05DF001 was not used; no water is under Y83.

## Photos saved

None. No openly licensed photograph showing a Y83 deck was found.

## Not downloaded

Openly licensed, checked and skipped because no Y83 deck can be identified in the frame:

- [Henday Yellowhead 1](https://commons.wikimedia.org/wiki/File:Henday_Yellowhead_1.jpg), acefitt, 6 October 2016, CC BY-SA 2.0. Night view under the H50 decks. A sign gantry reads "Exit 400B/403 Broadmoor Blvd. Sherwood Dr. 400 m", so the camera is about 400 m before the Y83 off-ramp, in H50. The decks shown are H50's.
- [Henday Yellowhead 2](https://commons.wikimedia.org/wiki/File:Henday_Yellowhead_2.jpg), [Anthony Henday Dr at Yellowhead Trail, Strathcona County](https://commons.wikimedia.org/wiki/File:Anthony_Henday_Dr_at_Yellowhead_Trail,_Strathcona_County.jpg) and [Anthony Henday Drive Interchange Edit 1](https://commons.wikimedia.org/wiki/File:Anthony_Henday_Drive_Interchange_Edit_1.jpg), acefitt, 6 October 2016, CC BY-SA 2.0. H50 flyovers and decks. Commons gives 53.5694, -113.3429 for all of them, in H50.
- [AB216nRoad-Exit54-TCH16ew (33671887832)](https://commons.wikimedia.org/wiki/File:AB216nRoad-Exit54-TCH16ew_(33671887832).jpg), formulanone, 5 March 2017, CC BY-SA 2.0. Henday northbound at exit 54; a sign mentions Broadmoor Blvd. No Y83 structure in the frame.
- [AB16 West - AB216 Overpasses - CP4432 (29552169297)](https://commons.wikimedia.org/wiki/File:AB16_West_-_AB216_Overpasses_-_CP4432_(29552169297).jpg), formulanone, 5 April 2017, CC BY-SA 2.0. The H50 decks (as recorded in the Y82 brief).
- [Henday Yellowhead map](https://commons.wikimedia.org/wiki/File:Henday_Yellowhead_map.png), Acefitt, CC BY-SA 2.0 / ODbL. A plan of H50; already in the H50 folder.
- [IMGP7557](https://commons.wikimedia.org/wiki/File:IMGP7557_(15828574720).jpg) and [IMGP7560](https://commons.wikimedia.org/wiki/File:IMGP7560_(15828570890).jpg), KMW2700, 2014, CC BY-SA 2.0. 17 Street NE at the CN Clover Bar yard, 1.1 km north. Not Y83.

Not openly licensed. URL only:

- [januszsl, Flickr, construction of the Henday / Yellowhead interchange, 21 September and 12 October 2014](https://www.flickr.com/photos/160950421@N07/), about seventeen frames. CC BY-NC-ND 2.0. Not checked for Y83 content and not saved.
- The Province of Alberta aerial in the CTV article. No open licence stated.

## Street photos (Mapillary)

4 street-level images in `street/`, list and licence note in `street/SOURCES.md`. Gathered 2026-12-14. Mapillary images are user photos, not necessarily taken of this structure's finished state.
