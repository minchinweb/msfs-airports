# H47 (east part) Henday over Victoria Trail and the CN lines: sources

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), files 85098, 85099, 85100, read 2026-12-24 | Spans, girder type, skew, clear roadway, clearance. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data |
| OpenStreetMap API map read, 2026-12-24 | Plan geometry and deck outlines, clipped to a box around the site. No elevations. | ODbL |
| NRCan HRDEM `AB-Edmonton-1m`, filled from `NRCAN-Edmonton_2018-1m`, read 2026-12-24 | 2018 LiDAR: levels, deck edges, openings. | OGL Canada |
| City of Edmonton 2019 orthophoto, read 2026-12-24 | Retaining walls, joints, skews, lane lines, medians, lamps. | Licence not confirmed; measuring reference only, not committed |

Not searched: inspection PDFs, Commons and Mapillary photos.
