# L416 CN over Highway 21: sources

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), read 2026-12-27 | The records near the site, stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data |
| OpenStreetMap API map read, 2026-12-27 | Plan geometry, clipped to a box around the site. No elevations. | ODbL |
| NRCan HRDEM `AB-Edmonton-1m`, filled from `NRCAN-Edmonton_2018-1m`, read 2026-12-27 | 2018 LiDAR: levels, deck edges, openings. | OGL Canada |
| Google Street View, July 2026, viewed 2026-12-27 from 53.5649, -113.2468 and 53.5658, -113.2469 | Piers, girders, railings, colours. | © Google. Looked at only; not in git. |
| Mapillary frame in `street/` | Second view. | CC BY-SA 4.0 |

The City aerial does not reach this site.
