# Y80 CN over 50 Street: sources

- [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-22: STRU_ID 41698, file 82248, structure 1. Four spans of 13.9, 17.4, 17.4 and 13.9 m, type PB, 10.1 m gross deck.
- OpenStreetMap API 0.6 map call (ODbL), read 2026-12-22: `geometry.json`.
- City of Edmonton 2019 aerial and 2018 LiDAR (NRCan HRDEM 1 m), fetched with `fetch-site-data.py Y80`. The clips are gitignored. Used for deck edges, abutments, piers and levels.
- Mapillary: one frame, see `street/SOURCES.md`.
