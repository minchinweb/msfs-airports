# C123 Grant Moellmann Bridge — sources

No openly licensed photograph of these bridges was found, so `photos\` is empty.

Street-level frames are in `street\`, with their own `street\SOURCES.md` (Mapillary, licence unconfirmed). All were taken on Gretzky Drive; none from the tracks or the path underneath.

## Measurements

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-14 | 81772-1 "CAPILANO/CNR (B270)", visual identifier N, and 81772-2 "CAPILANO/CNR (B271)", S. "CAPILANO DRIVE OVER CNR AND LRT AT EDMONTON", located over "RAILWAY CNR ,RAILWAY LRT", in service 1995. Span type WG. One span of 51.4 m each. Skew -48°. Clear roadway 13.1 m each; gross deck 16.6 m (N) and 18.1 m (S). Abutments on steel piles. Deck PCONC. Wearing surface polymer-modified ACP. Theoretical vertical clearance under 7 m. Deck height, measured clearances, sidewalk widths and grade blank. Load ratings 28, 49, 62 t. Condition 55.6 and 66.7; sufficiency 57.5 and 62.0; last inspection 10 July 2024; replacement 2047 and 2063; $5.93 million each. Every column is in `geometry.json`. | Government of Alberta open data. |
| [Alberta Bridge Load Evaluation Manual v1.1, December 2016 (PDF)](https://open.alberta.ca/dataset/a4e612a5-33e7-470e-920e-6f2303e8af7c/resource/d3201fdd-4232-4931-9470-ad458e6225a5/download/2016-bridge-load-evaluation-manual-version-1.1-december-2016.pdf) | WG: welded steel girders, I or box. | Government of Alberta. Text used. |
| `docs/edmonton-bridges/bridge-geometry.json` and the OpenStreetMap API, read 2026-12-14 | The two decks (`bridge:name` Grant Moellmann Bridge), the west footway, the outline 1104489861, the approaches, and the tracks and path underneath (Capital Line 22976101 and 424294533, disused CN 37833415, LRT Shared Pathway 265955560). No elevations. | ODbL. Geometry only; see `geometry.json`. |

A web search for "Grant Moellmann" bridge Edmonton returned nothing about this bridge. No City of Edmonton project page and no Alberta inspection form (404 for 81772-1 and -2) were found.

## Not downloaded

- No openly licensed photograph of C123 was found on Wikimedia Commons (searched by location within 600 m and by name). The nearby Commons files are concert and event photos at the arena.
