# H53 Henday / Whitemud Drive east: sources

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), file 81157 | Read 2026-12-15. 81157-1 and -2: IN SERVICE major bridges, 1997, "WHITEMUD DRIVE OVER HIGHWAY 216, AT E BOUNDARY OF EDMONTON". Spans 29, 37, 37, 29 m (132 m). Span type CBC. Precast concrete deck. Clear roadway 16.1 m, gross deck 17.6 m. Clearance 5.5 m (-1) and 5.4 m (-2). Concrete pier caps and shafts, pile-founded abutments. Located-on and located-over road codes. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data. Text used. |
| OpenStreetMap API 0.6, map call (lon,lat) -113.3560,53.4770 to -113.3290,53.4890, read 2026-12-15 | Deck ways 62049763 and 62049895, the Whitemud approaches, the Henday carriageways and the C-D roads under the decks. No elevations. | ODbL. Geometry only; see `geometry.json`. |
| NRCan HRDEM, `NRCAN-Edmonton_2018-1m` and `AB-Edmonton-1m` (via `fetch-site-data.py`) | DTM and DSM clips in `elevation/` (gitignored), no empty cells. | Open Government Licence - Canada. |
| City of Edmonton 2019 RGB orthophoto (via `fetch-site-data.py`) | `aerial/ortho-2019.jpg` (gitignored). Blank east of the city limit. | City of Edmonton open data. |

Not searched this session: inspection PDFs, Commons and Mapillary photos.
