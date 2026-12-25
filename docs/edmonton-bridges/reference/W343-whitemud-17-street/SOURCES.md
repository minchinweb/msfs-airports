# W343 Whitemud / 17 Street: sources

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), files 85248 and 85046, read 2026-12-23 | Spans, girder type, skew, widths, clearance. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data |
| OpenStreetMap API | Plan geometry. No elevations. | ODbL |
| NRCan HRDEM 1 m, 2018 Edmonton flight | Road, deck and ground levels. | OGL Canada |
| City of Edmonton 2019 aerial | Joints, deck edges, lane lines, barriers, wingwalls. Not committed; `aerial/ortho-2019.json` says how it is georeferenced. | City of Edmonton |
| Mapillary, five frames in `street/` | Railings, barriers, girder type. | CC BY-SA 4.0, credits in `street/SOURCES.md` |
