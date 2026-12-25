# S106 Sherwood Park Freeway / Argyll Road: sources

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-24 | Spans, girder type, skew, widths. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data |
| OpenStreetMap API map reads, -113.48,53.508 to -113.355,53.524, 2026-12-24 | Plan geometry. No elevations. | ODbL |
| NRCan HRDEM `AB-Edmonton-1m`, 2018 LiDAR (`fetch-site-data.py S106`) | Road and deck levels, deck edges. | OGL Canada |
| City of Edmonton 2019 orthophoto (`fetch-site-data.py S106`) | Joints, skew, lane lines. | Licence not confirmed; not committed |
| Mapillary frames in `street/` | See `street/SOURCES.md`. | CC BY-SA 4.0 |
