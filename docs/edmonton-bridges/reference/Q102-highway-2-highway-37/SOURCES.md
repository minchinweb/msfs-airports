# Q102 Highway 2 / Highway 37: sources

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), file 79464, read 2026-12-24 | Spans, girder type, widths, clearance. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data |
| OpenStreetMap API map read, 2026-12-24 | Plan geometry, clipped to a box around the site. No elevations. | ODbL |
| NRCan HRDEM `AB-Edmonton-1m`, filled from `NRCAN-Edmonton_2018-1m`, read 2026-12-24 | 2018 LiDAR: levels, deck edges, openings. | OGL Canada |
| Esri World Imagery, read 2026-12-24 | Joints, skews, lane lines. The City of Edmonton 2019 orthophoto is blank here. | Esri terms of use; measuring reference only, not committed |

Not searched: inspection PDFs, Commons and Mapillary photos.
