# R321 sources

- Alberta Transportation, Structure-Export.csv (https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), rows with FILE_NUMBER 74452, read 2026-12-14. Non-empty fields are saved in `alberta-74452.json`.
- OpenStreetMap API 0.6 map call, box -113.246,53.700 to -113.228,53.715, read 2026-12-14. Saved as `osm-map.xml` (ODbL).
  The full extract is not kept; `geometry.json` holds every way used. Re-fetch with the same box.
- Global News, "Alberta Highway 15 twinned..." (https://globalnews.ca/news/5795810/alberta-highway-15-twinned-fort-saskatchewan): pedestrian bridge underneath the new highway bridge.
- Canadian Consulting Engineer, "Twinning Alberta's Highway 15" (https://canadianconsultingengineer.com/features/twinning-albertas-highway-15): 330 m bridge with an architectural underslung pedestrian bridge. Seen only as a search-result summary, not read in full.
- Wikipedia, Alberta Highway 15 (https://en.wikipedia.org/wiki/Alberta_Highway_15): new bridge opened October 2022, path July 2023. Seen only as a search-result summary.
- 2018 LiDAR (NRCan HRDEM AB-Edmonton-1m, NRCAN fill) clips, via `docs/edmonton-bridges/fetch-site-data.py R321`; `elevation/profiles.csv` from `lidar_pil.py`. The City 2019 ortho is blank here (outside the city).
