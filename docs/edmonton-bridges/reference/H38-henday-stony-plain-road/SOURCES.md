# H38 Henday / Stony Plain Road: sources

No photograph was saved to `photos/`. No openly licensed elevation or deck still of this interchange was searched in depth on Commons; Mapillary street frames are in `street/` (see `street/SOURCES.md`).

| Source | What it supplies | Licence / access |
| --- | --- | --- |
| [Alberta Transportation BIM inspections, file 81038](https://www.transportation.alberta.ca/planningtools/Inspections/81038-1.pdf) (also -2, -5, -8, -9; -6 and -7 repeat S1-6 and S2-7) | S1-6, S2-7, N2-5, NW-8, SE-9: spans, girder counts, clear roadway, roadway width, skew, piers, ACP wearing surface, no sidewalk. Inspected 24 Jan 2013. PDF numbers do not equal structure numbers. No PDF was found for N1-1 (-3, -4, -10 to -15 return 404). | Public |
| [Alberta geospatial structures layer, file 81038](https://geospatial.alberta.ca/mimas/rest/services/transportation/structures/MapServer/1) | Six MAJOR BRIDGE records (N1 #1, N2 #5, S1 #6, S2 #7, NW #8, SE #9), all first in service 2011, with points. Sign and pole structures ZN/ZE/ZS/ZW 1-3 are not decks. | Alberta open data |
| [Alberta Structure-Export.csv](https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), file 81038, read 2026-12-23 | N1's spans, skew and clear roadway, and the skews of NW and SE. Stored in `geometry.json`, `alberta_structures`. | Government of Alberta open data |
| [Wikipedia, Anthony Henday Drive](https://en.wikipedia.org/wiki/Anthony_Henday_Drive) | "A $168 million interchange that included seven bridges was constructed at Stony Plain Road." Combination interchange, exit 21. Opening year not stated. | CC BY-SA |
| [Alberta vertical bridge clearances](https://www.transportation.alberta.ca/content/doctype260/production/trans-vertical-bridge-clearances.pdf) | Checked for 16A under 216: no entry found. | Public |
| OpenStreetMap API map read, bbox 53.532,-113.668,53.548,-113.650, 2026-11-09, and `bridge-geometry.json` H38 object (2026-10-14) | Plan geometry only. No elevations. | ODbL |
| NRCan HRDEM `NRCAN-Edmonton_2018-1m`, retrieved 2026-11-09 | 2018 LiDAR DSM/DTM, CGVD2013. See `elevation/README.md`. | OGL Canada |
| City of Edmonton 2019 Pictometry ortho (`aerial/`) | Measuring reference only; licence unconfirmed; gitignored. | Not redistributable |
| Mapillary, 5 frames | Street level, CC BY-SA 4.0, creators credited in `street/SOURCES.md`. | CC BY-SA |

## Not downloaded
None.
