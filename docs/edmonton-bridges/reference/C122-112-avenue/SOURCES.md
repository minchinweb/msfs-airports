# C122 112 Avenue grade separation — sources

No openly licensed photograph of this bridge was found, so `photos\` is empty.

Street-level frames are in `street\`, with their own `street\SOURCES.md` (Mapillary, licence unconfirmed). They are from 2018, before the 2026 to 2027 rehabilitation.

## Measurements

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-14 | 02428-1 "112AVE / CAPILANO GRADE SEPARATION ( B139 )", "112 AVENUE OVER WAYNE GRETZKY DRIVE GRADE SEPARATION AT EDMONTON", in service 1972. Span type FC. Spans 13.4, 33.5, 13.4 m. Nominal 60.3 m. Skew 16°. Clear roadway 25.6 m, gross deck 33.2 m. Concrete caps and shafts. Abutments on concrete spread footings. Deck precast concrete. Wearing surface silica-fume concrete. DECK_HEIGHT 7.3 (unit and datum not stated). Clearances, sidewalk widths and grade blank. Condition 33.3, sufficiency 34.5, last inspection 25 July 2024, replacement 2030, $10 million. Every column is in `geometry.json`. | Government of Alberta open data. |
| [Alberta Bridge Load Evaluation Manual v1.1, December 2016 (PDF)](https://open.alberta.ca/dataset/a4e612a5-33e7-470e-920e-6f2303e8af7c/resource/d3201fdd-4232-4931-9470-ad458e6225a5/download/2016-bridge-load-evaluation-manual-version-1.1-december-2016.pdf) | Appendix B 1.6.2: FC channel girders, about 1963 to 1975, 10.7 to 36.6 m, depths 1041 to 1270 mm, shear keys and connector bolts, HS20. Appendix A: BIS also files precast prestressed concrete frames as FC. | Government of Alberta. Text used. |
| [City of Edmonton, 112 Avenue Bridge Over Wayne Gretzky Drive Rehabilitation](https://www.edmonton.ca/projects_plans/roads/112-ave-wayne-gretzky-rehab) (also edmonton.ca/112AveBridgeRehab) | Built 1972, first rehabilitation 1997. September 2026 update: work began spring 2026; deteriorated elements; new shared pathway on the north side; phase 1 in 2026, phase 2 in 2027; one through lane and one turning lane each way during work; complete in 2027. Reasons: poor road condition and corroded bridge rails; life extended at least 30 years. Project location 53.56293, -113.44656. | City of Edmonton. Text used. |
| [City of Edmonton, 112 Avenue Bridge Rehabilitation display boards, April 2026 (PDF)](https://www.edmonton.ca/sites/default/files/public-files/documents/112ave-display-boards.pdf) | Rehabilitated design: two travel lanes each way and dedicated left-turn lanes; sidewalk kept on the south side; new shared pathway on the north side. Construction from April 2026 in two phases, traffic shifted to one side; ramps stay open; all lanes reopen in winter. Phase plans. | City of Edmonton. Text used. The plan drawings were not saved; some of their text is in an embedded font that did not extract. |
| `docs/edmonton-bridges/bridge-geometry.json` and the OpenStreetMap API, read 2026-12-14 | The two carriageways, the south sidewalk and north cycleway on the deck, the approaches and the Gretzky ways underneath (maxheight 4.8 and 5.1, mapper tags). No elevations. | ODbL. Geometry only; see `geometry.json`. |

No Alberta inspection form exists for 02428-1 (404). No source on the 1997 rehabilitation's scope was found.

## Not downloaded

- No openly licensed photograph of C122 was found on Wikimedia Commons (searched by location within 600 m and by name). The nearby Commons files are K-Days and Heritage Days event photos.
- The City's project-page photographs and display-board drawings. No open licence stated.
