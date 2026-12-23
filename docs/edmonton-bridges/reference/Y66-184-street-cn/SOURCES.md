# Y66 184 Street over CN at 118 Avenue: sources

- [Alberta Transportation, Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-22: STRU_ID 146059, file 85131, structure 1. One span of 18 m, type SCM, 26 degree skew, 32 m gross deck, 28.975 m clear roadway, 2.5 m left sidewalk.
- OpenStreetMap API 0.6 map call (ODbL), read 2026-12-22: `geometry.json`.
- City of Edmonton 2019 aerial and 2018 LiDAR (NRCan HRDEM 1 m), fetched with `fetch-site-data.py Y66`. The clips are gitignored. Used for deck edges, abutments, piers and levels.
- Mapillary: the frames near this bridge show the embankment only, so none is kept.
