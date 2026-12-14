# C121 Ada Boulevard flyover — sources

No openly licensed photograph of this bridge was found, so `photos\` is empty.

Street-level frames are in `street\`, with their own `street\SOURCES.md` (Mapillary, licence unconfirmed). They show the rigid frame and its inclined legs.

## Measurements

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-14 | 76880-1 "ADA BLVD FLYOVER (B114)", "LOCAL ROAD OVER ADA BOULEVARD AT EDMONTON", in service 1968. Span type FR. Spans 22.9, 48.8, 22.9 m. Nominal 94.6 m. Clear roadway 8.5 m, gross deck 11.3 m. Pier cap and shaft fields blank. Abutments on concrete spread footings. Deck PCONC. Wearing surface high-performance concrete. DECK_HEIGHT 12.8 (unit and datum not stated). Skew, theoretical length, clearances, sidewalk widths and grade blank. Condition 61.1, sufficiency 66.3, last inspection 1 August 2024, replacement 2052, $5.61 million. Every column is in `geometry.json`. | Government of Alberta open data. |
| [Alberta Bridge Load Evaluation Manual v1.1, December 2016 (PDF)](https://open.alberta.ca/dataset/a4e612a5-33e7-470e-920e-6f2303e8af7c/resource/d3201fdd-4232-4931-9470-ad458e6225a5/download/2016-bridge-load-evaluation-manual-version-1.1-december-2016.pdf) | Appendix A: "Other Bridges ... include steel rigid frame bridges (Span Type 'FR')". Section 9.6.2: frame legs carry axial load and moment. | Government of Alberta. Text used. |
| [CTV News, "Ada Boulevard closed Tuesday until September", 20 April 2021](https://www.ctvnews.ca/edmonton/article/ada-boulevard-closed-tuesday-until-september/) | Closed from 69 Street to 71 Street from 20 April 2021 for rehabilitation of the bridge and sidewalks over Gretzky Drive. About five months. Reopening planned 30 September. | News. Text used. |
| [CTV News, "City to add railing to Ada Boulevard bridge after Edmontonians voice safety concerns", 20 October 2021](https://www.ctvnews.ca/edmonton/article/city-to-add-railing-to-ada-boulevard-bridge-after-edmontonians-voice-safety-concerns/) | Reopened the first weekend of October 2021. New asphalt, deck joints, bridge railing, a wider shared-use path, new paint. Concern about the barrier height on the south side; temporary railing until a permanent one is fabricated; pedestrians to use the shared-use path. | News. Text used. |
| [CTV News, "Ada Boulevard reopens but some Edmontonians express safety concerns", 12 October 2021](https://www.ctvnews.ca/edmonton/article/ada-boulevard-reopens-but-some-edmontonians-express-safety-concerns) | Video summary only: the bridge reopened after renovations. | News. |
| `docs/edmonton-bridges/bridge-geometry.json` and the OpenStreetMap API, read 2026-12-14 | Ada Boulevard on the deck, the north path, the approaches and the Gretzky ways underneath. No elevations. | ODbL. Geometry only; see `geometry.json`. |

No City of Edmonton project page for the 2021 work was found. No Alberta inspection form exists for 76880-1 (404).

## Not downloaded

- No openly licensed photograph of C121 was found on Wikimedia Commons (searched by location within 600 m and by name). The 2007 Commons photo from the 106 Avenue overpass (saved in `../C120-106-avenue/photos/`) shows a green arched footbridge in the distance; that is B113 at 104A Avenue, not C121.
- The CTV video stills. Not openly licensed.
