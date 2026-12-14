# C120 106 Avenue grade separation — sources

The photo in `photos\` is openly licensed (CC BY-SA 3.0). It is a 1,920 px Wikimedia thumbnail; the full-size original was not fetched.

Street-level frames are in `street\`, with their own `street\SOURCES.md` (Mapillary, licence unconfirmed). They are the only views of the side elevation and piers.

## Measurements

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-14 | 76765-1 "106 AVE GRADE SEPARATION ( B111 )", "106 AVENUE OVER CAPILANO FREEWAY INTERCHANGE", in service 1968. Span type PB. Spans 19.8, 48.8, 13.7 m. Nominal 82.3 m, theoretical 94.5 m. Skew -21°. Clear roadway 18.9 m, gross deck 22.9 m. Concrete caps and shafts. Abutments on steel piles. Deck precast concrete. Wearing surface ACP with HRM and protection board. Power utilities attached. Clearances, deck height, sidewalk widths and grade blank. Condition 50.0, sufficiency 52.0, last inspection 24 July 2024, replacement 2036, $9.96 million. Every column is in `geometry.json`. | Government of Alberta open data. |
| [Alberta Bridge Load Evaluation Manual v1.1, December 2016 (PDF)](https://open.alberta.ca/dataset/a4e612a5-33e7-470e-920e-6f2303e8af7c/resource/d3201fdd-4232-4931-9470-ad458e6225a5/download/2016-bridge-load-evaluation-manual-version-1.1-december-2016.pdf) | Appendix B 1.6.5: PB girders are pre-tensioned box girder segments joined with cast-in-place joints and post-tensioned, 38 to 50 m spans, built in Alberta since about 1980. | Government of Alberta. Text used. |
| [Alberta Major Projects, 106 Avenue Bridge over Wayne Gretzky Drive](https://majorprojects.alberta.ca/details/106-Avenue-Bridge-over-Wayne-Gretzky-Drive/3786) | Rehabilitation, 2018 to 2019, $24.0 million, completed, developer City of Edmonton. Point 53.549278, -113.438568. | Government of Alberta. Text used. |
| [ConstructConnect, 106 Avenue over Wayne Gretzky Drive Bridge Rehabilitation](https://projects.constructconnect.com/details/3689814-106-avenue-over-wayne-gretzky-drive-bridge-rehabilitation&find_loc=-T5B-0A1) | Scope: deck rehabilitation, partial-depth concrete repairs, concrete barrier and bridge rails, sidewalk widening; 106 Avenue road work from 75 Street to Hardisty Drive. 1,500 m² deck repair, 158 m³ Class HPC concrete. Bid 31 May 2018, start 30 July 2018. | Commercial tender listing. Text used. Its $3.0 million value is flagged by the page itself as unreleased and is not used. |
| `docs/edmonton-bridges/bridge-geometry.json` and the OpenStreetMap API, read 2026-12-14 | The three road ways and the footway on the deck, the outline 934518281, the approaches and the Gretzky ways underneath (maxheight=5.3 mapper tags). No elevations. | ODbL. Geometry only; see `geometry.json`. |

No City of Edmonton project page for the 2018 to 2019 work was found. No Alberta inspection form exists for 76765-1 (404).

## Photos saved

| File | Shows | Source | Licence |
| --- | --- | --- | --- |
| `gretzky-drive-south-from-deck-2007.jpg` | Taken from the 106 Avenue overpass, 25 September 2007, looking south down Wayne Gretzky Drive. The road under C120: two carriageways, the concrete median barrier, the grassed embankment at left, light standards, and the green B113 footbridge (not C120) in the distance. The bridge itself is not in the frame. Before the 2018 rehabilitation. 1,920 px thumbnail. | [Commons, Johntwrl](https://commons.wikimedia.org/wiki/File:2007-09-25_Wayne_Gretzky_Drive_08.jpg) | CC BY-SA 3.0 |

## Not downloaded

- No openly licensed photograph of the C120 side elevation, piers or underside was found on Wikimedia Commons (searched by location within 600 m and by name).
- `2007-09-25 Forest Heights Rowland 06.jpg` (public domain) is a residential street. Not the bridge.
