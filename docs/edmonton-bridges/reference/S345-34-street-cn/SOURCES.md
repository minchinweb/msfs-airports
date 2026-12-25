# S345 Sherwood Park Freeway / 34 Street and CN: sources

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-24 | Spans, girder type, skew, widths. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data |
| Alberta inspections [76093-1](https://www.transportation.alberta.ca/planningtools/Inspections/76093-1.pdf), 76093-2 and [76094-1](https://www.transportation.alberta.ca/planningtools/Inspections/76094-1.pdf) | Girder count (27) and 5.1 m posting at 34 Street; pier caps on the CN decks. | Public |
| OpenStreetMap API map reads, -113.48,53.508 to -113.355,53.524, 2026-12-24 | Plan geometry. No elevations. | ODbL |
| NRCan HRDEM `AB-Edmonton-1m`, 2018 LiDAR (`fetch-site-data.py S345`) | Road and deck levels, deck edges. | OGL Canada |
| City of Edmonton 2019 orthophoto (`fetch-site-data.py S345`) | Joints, skew, lane lines. | Licence not confirmed; not committed |
| Mapillary frames in `street/` | See `street/SOURCES.md`. | CC BY-SA 4.0 |
