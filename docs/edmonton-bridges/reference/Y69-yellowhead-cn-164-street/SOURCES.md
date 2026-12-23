# Y69 CN over Yellowhead at 164 Street: sources

- [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv): STRU_ID 40994, file 79067, structure 1. Spans, type code, year, widths and clearance where listed.
- OpenStreetMap API 0.6 map call (ODbL), read 2026-12-21: `geometry.json`.
- City of Edmonton 2019 aerial and 2018 LiDAR (NRCan HRDEM 1 m), fetched with `fetch-site-data.py Y69`. The clips are gitignored. Used for deck edges, joints and levels.
