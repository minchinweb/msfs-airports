# Y82 Yellowhead / 17 Street — sources

No openly licensed photograph of the Y82 decks was found, so `photos\` is empty. The City's drawings and the Mapillary frames are the only views of the structures. They are listed below.

## Measurements and status

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), files 76653, 76654, 76655, 82181, 73798 | One row per file, read 2026-12-14. Span lengths and count, span type (RB, WG, RG), nominal and theoretical length, skew, total clear roadway, gross deck width, theoretical vertical and horizontal clearance under, the field DECK_HEIGHT, pier cap and shaft material, deck material, wearing surface, owner, structure names (B133, B142, B134, B058, B050), last inspection, and coordinates. All five say MAJOR BRIDGE, IN SERVICE. Stored whole in `geometry.json`, `alberta_structures`. | Government of Alberta open data. Text used. |
| [Alberta geospatial structures layer, MapServer/1](https://geospatial.alberta.ca/mimas/rest/services/transportation/structures/MapServer/1) | Locations of the same five bridges, each within 2 m of the export coordinates, and three 2016 sign structures of H50's file 76652 in the same box. No other bridge within 600 m. Queried 2026-12-14. | Government of Alberta. |
| Alberta BIM inspection PDFs, `https://www.transportation.alberta.ca/planningtools/Inspections/<file>-1.pdf` | HTTP 404 for 76653-1, 76654-1, 76655-1, 82181-1 and 73798-1 on 2026-12-14. Also 404 without the `-1`. | Not available. |
| [City of Edmonton, 17 Street Bridges Replacement](https://www.edmonton.ca/projects_plans/roads/17-street-bridges-replacement) | Both 17 Street bridges over Yellowhead Trail will be replaced. Closed to all traffic from 22 October 2026. Demolition of the structure over Yellowhead eastbound starts in late October 2026, then foundations and substructure. 2027: the eastbound bridge is built, and the westbound one is demolished. 2028: the westbound superstructure, "conjoining of the two bridge structures", and removal of the temporary crossovers. The inside eastbound lane is closed under the 17 Street bridge from 24 November to 15 December 2026. Read 2026-12-14. | City of Edmonton. Text used. |
| [City construction bulletin, October 2026 (PDF)](https://www.edmonton.ca/sites/default/files/public-files/documents/17-street-construction-bulletin-october2026.pdf) | Contractor Alberco Construction Ltd. The eastbound structure is demolished and rebuilt first, then the westbound. About two years. Paving of 17 Street from 116 Avenue to Hayter Road. | City of Edmonton. Text used. Figures not saved. |
| [City crossover map, June 2026 (PDF)](https://www.edmonton.ca/sites/default/files/public-files/documents/17-street-bridges-replacement-2026-06.pdf) | Names the decks: B142/B533 is the South 17 St Bridge, B133/B534 is the North 17 St Bridge. Locations of the two Yellowhead crossovers: one at Victoria Trail and one east of 17 Street. | City of Edmonton. Not saved. |
| [City information boards, fall 2026 (PDF)](https://www.edmonton.ca/sites/default/files/public-files/documents/17street-information-boards-presentation.pdf) | Demolition elevations of both decks. B142: abutment 1, pier 1, pier 2, abutment 2; existing girders; pier columns on pier piles; abutments on piles; Yellowhead eastbound underneath shown as a shoulder, four lanes and a shoulder, one lane dimensioned 3.7. B133: abutments, two piers on pile caps and piles; Yellowhead westbound through lanes in the middle span and the westbound ramp in the north span; an existing MSE wall at the north abutment. Stage dimensions 4.8, 1.0 and 2.5 also appear in the staging section. Crossover operations. Completion in fall 2028. | City of Edmonton. Text used. The drawings were not scaled, and no length was read from them. Not saved. |
| [City detour plans, fall 2026 (PDF)](https://www.edmonton.ca/sites/default/files/public-files/documents/17street-bridges-replacement-detours-fall2026.pdf) | Detour routes. Plan labels B133/B534 and B142/B533. | City of Edmonton. Not saved. |
| [Global News, 15 November 2014](https://globalnews.ca/news/1673974/portion-of-yellowhead-trail-to-close-sunday-afternoon-for-bridge-work/) | CN closed the westbound Yellowhead at 17 Street for three hours "to replace the existing rail bridge span". No bridge named, and no new span described. | News article. Text used. |
| [Wikipedia, Yellowhead Trail](https://en.wikipedia.org/wiki/Yellowhead_Trail), junction list | Exit 400, km 24.0, Hayter Road / 17 Street NW, interchange, signed as exit 400A. Next exit east is Anthony Henday Drive (Highway 216 exit 54). | CC BY-SA. Text only. The junction-list row carries no separate citation. |
| `docs/edmonton-bridges/bridge-geometry.json`, Y82 object, retrieved 2026-10-14, checked live 2026-12-14 | OpenStreetMap ways: five bridge ways (two road, three rail), the 17 Street approaches, the CN tracks, the Yellowhead carriageways under the decks, and the H50 ramps. Node lists match the live API on 2026-12-14. No elevations. | ODbL. Geometry only; see `geometry.json`. |

Searched with no Y82 result: HistoricPlaces.ca, Structurae, Edmonton City as Museum Project, Wikimedia Commons (text search and a 1.5 km geosearch), and Openverse (Flickr and others). No engineering paper on these bridges was found. Environment Canada gauge 05DF001 was not used; it is a river gauge, and no water is under Y82.

## Photos saved

None. No openly licensed photograph showing a Y82 deck was found.

## Not downloaded

Openly licensed, checked and skipped because no Y82 deck is in the frame:

- [IMGP5724 (37979990621)](https://commons.wikimedia.org/wiki/File:IMGP5724_(37979990621).jpg), KMW2700, 24 September 2017, CC BY-SA 2.0. Described as "17 Street NW to Hayter Road and Yellowhead Trail". A wide road, a sign for Hayter Road ahead and Yellowhead Trail west to the right, and embankments in the distance. No bridge visible, and the camera position is not given.
- [AB16 West - AB216 Overpasses - CP4432 (29552169297)](https://commons.wikimedia.org/wiki/File:AB16_West_-_AB216_Overpasses_-_CP4432_(29552169297).jpg), formulanone, 5 April 2017, CC BY-SA 2.0. H50's Henday decks over the Yellowhead and the CPR. That is H50, not Y82.
- [TCH16 West from AB216 Signs (29552172267)](https://commons.wikimedia.org/wiki/File:TCH16_West_from_AB216_Signs_(29552172267).jpg), formulanone, 6 April 2017, CC BY-SA 2.0. An H50 ramp under an H50 deck. A low overpass on the horizon is not identifiable.
- [Clover Bar Bridges (railway and highway - HWY 16) - Edmonton - CA - May 2015](https://commons.wikimedia.org/wiki/File:Clover_Bar_Bridges_(railway_and_highway_-_HWY_16)_-_Edmonton_-_CA_-_May_2015.JPG), Kmw2700, CC BY-SA 4.0. The river bridges R317 and R318, west of Y82.

Not openly licensed. URL only:

- The demolition elevations, crossover map and detour plans in the City PDFs above. No open licence stated.

## Street photos (Mapillary)

4 street-level images in `street/`, list and licence note in `street/SOURCES.md`. Gathered 2026-12-14. Two show a Y82 structure: the south CN rail bridge, and the south 17 Street deck (B142) as it stood in 2018. B142 has been under demolition since late October 2026.
