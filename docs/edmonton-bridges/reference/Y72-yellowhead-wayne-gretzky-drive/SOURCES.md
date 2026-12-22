# Y72 Yellowhead / Wayne Gretzky Drive: sources

- [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv): STRU_ID 41696, file 82246, structure 1. Span, type code, year, deck material.
- OpenStreetMap API 0.6 map call (ODbL), read 2026-12-21: `geometry.json`.
- City of Edmonton 2019 aerial and 2018 LiDAR (NRCan HRDEM 1 m), fetched with `fetch-site-data.py Y72`. The clips are gitignored. Used for the walls, slab edges and levels.
