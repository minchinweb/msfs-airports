# H282 Petroleum Way: sources

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), file 77416, read 2026-12-23 | Spans, girder type, skew, clear roadway, clearance. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data |
| OpenStreetMap API map read, bbox 53.558,-113.362,53.578,-113.328, 2026-11-09 | Plan geometry and deck outlines. No elevations. | ODbL |
| NRCan HRDEM `AB-Edmonton-1m` and `NRCAN-Edmonton_2018-1m`, retrieved 2026-11-09 | 2018 LiDAR levels, read from the H50 clip. | OGL Canada |
| Alberta BIM inspection 77416-1 | Read, not used: it is the overpass that the 2016 bridges replaced. | Public |
