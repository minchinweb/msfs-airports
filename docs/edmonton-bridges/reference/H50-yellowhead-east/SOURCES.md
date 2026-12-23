# H50 Henday / Yellowhead east: sources

Photos in `photos\` are openly licensed (CC BY-SA 2.0 on Wikimedia Commons). Each is a 1920 px Wikimedia thumbnail. The full originals were not fetched. Nothing in `photos\` was scaled or measured. A file that was useful but not open is listed under "Not downloaded" with the URL only.

Three photos were saved. They are the only open-licence photos found for this junction. Neighbouring junction frames on Commons are different structures and were not saved.

## Photos

| File | What it shows | URL | Licence |
| --- | --- | --- | --- |
| `photos\h50-henday-yellowhead-interchange-edit1.jpg` | Night view of the junction, 1920 px. Three visible levels: a high curved ramp on the right with a single wide column and a deck underside that looks steel-framed, a middle deck with a row of multi-column bents, and a low curved ramp at left with a single column. The lit road at ground level is the Yellowhead. Commons description: "Anthony Henday Drive interchange over Yellowhead Trail, Strathcona County immediately east of Edmonton, Alberta. Construction was completed in 2016." Photographer acefitt, 6 October 2016. Camera position per the Commons metadata 53.5694, -113.3429. | [Anthony Henday Drive Interchange Edit 1](https://commons.wikimedia.org/wiki/File:Anthony_Henday_Drive_Interchange_Edit_1.jpg) | CC BY-SA 2.0, attribution required |
| `photos\h50-exit54-northbound-sign.jpg` | Northbound Henday approach at the exit 54 sign gantry, 1920 px. Commons description: "At exit 54 for Yellowhead Trail NW and Yellowhead Highway." Photographer formulanone, 5 March 2017. Shows the signing for the junction. It was not used for any structure measurement. | [AB216nRoad-Exit54-TCH16ew](https://commons.wikimedia.org/wiki/File:AB216nRoad-Exit54-TCH16ew_(33671887832).jpg) | CC BY-SA 2.0, attribution required |
| `photos\h50-osm-interchange-map.png` | OpenStreetMap plan of the Henday and Yellowhead junction, 1920 px. Plan only. No heights. Commons description: "OpenStreetMap of Anthony Henday Drive and Yellowhead Trail in Strathcona County, Alberta." Acefitt, 4 December 2016. | [Henday Yellowhead map](https://commons.wikimedia.org/wiki/File:Henday_Yellowhead_map.png) | CC BY-SA 2.0 on the image. The map data is OpenStreetMap contributors' data, ODbL. |

## Text sources

| Source | What it supplies | URL | Access |
| --- | --- | --- | --- |
| Wikipedia, Alberta Highway 216 (Anthony Henday Drive) | Northeast leg opened 1 October 2016. Contract signed May 2012, sod turning 16 July 2012. "Complex interchange at Yellowhead Trail includes several braided ramps, connections to adjacent roads, and is bisected by a railway line." Two new semi-directional flyovers and one loop ramp for eastbound-to-northbound. Photo caption: "a hybrid design with braided ramps and high-capacity third-level flyovers." Exit 54 is a combination interchange with Highway 16 exit 400. Northeast project totals: nine interchanges, two road flyovers, eight rail flyovers, 47 bridge structures, 13 existing bridges demolished. Lane counts as of April 2020: Highway 16 to Baseline Road 6 lanes. | [Alberta Highway 216](https://en.wikipedia.org/wiki/Alberta_Highway_216) | Wikipedia text, CC BY-SA (cite its sources). Read through a fetch that summarised the page. Its reference list was truncated in the read, so notes 56, 59, 61 and 63 are cited by number only. |
| Wikimedia Commons, Anthony Henday Drive Interchange Edit 1 (file page) | Caption and metadata: "Construction was completed in 2016." GPS 53.5694, -113.3429 (camera position). | [File page](https://commons.wikimedia.org/wiki/File:Anthony_Henday_Drive_Interchange_Edit_1.jpg) | CC BY-SA 2.0 |
| Global News, "Anthony Henday Yellowhead Trail interchange opens Saturday in Edmonton" | Interchange "finally open to free flowing traffic" after three years of construction. Undated in the search result. The page was not fetched. | [Global News](https://globalnews.ca/news/158113/anthony-henday-yellowhead-trail-interchange-opens-saturday-in-edmonton) | Search summary only |
| Strathcona County, "New rail overpass supports residential, commercial and industrial growth" (30 October 2023) | A rail overpass at Range Road 231, north of Highway 16. Not this junction. Recorded so the rail structure is not mistaken for H50. | [Strathcona County news](https://www.strathcona.ca/council-county/news/news/2023/10/30/new-rail-overpass-supports-residential-commercial-and-ind-growth/) | Search summary only |
| Alberta, bridge management page | Lists a "Bridge Structure Export" CSV. The export was not found in search. Inventory data is in TIMS; external access is by request. | [Alberta bridge management](https://www.alberta.ca/bridge-management) | Search summary only |
| Edmonton City, Anthony Henday Ongoing and Future Projects NW NE (PDF) | Planned to hold the City's northeast Henday project status. Not read. | [PDF](https://www.edmonton.ca/documents/PDF/Anthony_Henday_Ongoing_and_Future_Projects_NW_NE.pdf) | HTTP 502 when fetched on 2026-11-23. Not read. |
| Alberta Transportation, Structure-Export.csv, files 76652, 76650, 78972 | Twelve 2016 major bridges in service: span lengths and count, girder type (WG, NU), nominal length, skew, total clear roadway, theoretical vertical clearance under, located on / over. 76652: N-3, S-4, NW1-5, NW2-6, SE-7, NW3-8, ES-9; 76650: N-4, S-5, NW-6 (over the WS ramp and CPR); 78972: N-1, S-2 (over the CN Clover Bar yards). REMOVED rows (1971, 1974) are the old interchange. Read 2026-12-14; stored in `geometry.json` under `alberta_structures`. | [Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv) | Government of Alberta open data. Text used. |
| Alberta geospatial structures layer | Locations and names of the same structures and the sign structures (not decks). Queried 2026-12-14. | [MapServer/1](https://geospatial.alberta.ca/mimas/rest/services/transportation/structures/MapServer/1) | Government of Alberta. |
| OpenStreetMap API 0.6 (map call) | Ramp chains, Henday and Yellowhead carriageways, CPR and CN rail lines; box 53.556, -113.365 to 53.584, -113.330. Read 2026-12-14; stored under `ramps_added_2026_12_14`. | api.openstreetmap.org | ODbL |
| OpenStreetMap `man_made=bridge` outlines | Twelve deck footprints, API read 2026-11-09 on the `bridges-refs` branch. Stored under `bridge_outlines`. | api.openstreetmap.org | ODbL |
| Alberta vertical bridge clearances | "16 (Yellowhead Trail) under 216 (Anthony Henday Dr NE) in Edmonton": 7.1 m E, 7.1 m W; 5.9 m E for the EB ramp to 216 NB. No structure number is given; it is the only northeast row for Henday over 16. | [PDF](https://www.transportation.alberta.ca/content/doctype260/production/trans-vertical-bridge-clearances.pdf) | Public |
| Alberta BIM inspections 76650-1, -2, 76652-1, 77416-1 | Read on the `bridges-refs` branch, not used: they describe the 1969 to 1974 overpasses that the 2016 interchange replaced. | [76652-1](https://www.transportation.alberta.ca/planningtools/Inspections/76652-1.pdf) | Public |
| OpenStreetMap, bridge-geometry extract | H50 object: 22 ways (bridge, ramp, approach, cross road). Y83 object read for exclusions. | `docs/edmonton-bridges/bridge-geometry.json` (retrieved 2026-10-14) | Repo file, ODbL |

## Checked, nothing found for H50

- Structure-Export.csv (Alberta Transportation). Not reachable in the 2026-11-23 search; read on 2026-12-14 (see the table above). BIM inspection PDFs for files 76652, 76650 and 78972 return HTTP 404.
- HistoricPlaces.ca. Not searched for this junction.
- Structurae. No entry for this junction was found in search.
- Engineering papers. None for this junction was found.
- Edmonton City as Museum. Not searched for this junction.
- Rail operator. Identified 2026-12-14 from OSM and the Alberta export: CPR (Scotford Subdivision) under the 76650 decks, CN (Clover Bar yard, Wainwright Subdivision) under the 78972 decks.

## Not downloaded

- Commons category "Anthony Henday Drive and Yellowhead Trail east interchange". Other files in that category were not reviewed for licence or view. Check the category before adding more photos.
- Commons "Henday Yellowhead 1" (Wikipedia file, `File:Henday_Yellowhead_1.jpg`). It appeared in search. Not fetched. Its licence and framing were not checked.

## Street photos (Mapillary)

10 street-level images in `street/`, list and licence note in `street/SOURCES.md`. Gathered 2026-11-23. Mapillary images are user photos, not necessarily taken of this structure's finished state.
