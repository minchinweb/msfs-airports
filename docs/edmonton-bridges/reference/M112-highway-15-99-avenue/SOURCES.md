# M112 sources

- Alberta Transportation, Structure-Export.csv (https://www.transportation.alberta.ca/PlanningTools/Data/Bridge/Structure-Export.csv), rows with FILE_NUMBER 74539, 74540 and 77530, read 2026-12-14. Their non-empty fields are saved in `geometry.json` under `alberta_structures`.
- OpenStreetMap API 0.6 map call, box -113.2350,53.6985 to -113.2190,53.7065, read 2026-12-14 (ODbL). The extract is not kept; `geometry.json` holds every way used. Re-fetch with the same box.
- 2018 LiDAR (NRCan HRDEM AB-Edmonton-1m) clips, via `docs/edmonton-bridges/fetch-site-data.py M112`. The clips are gitignored; `elevation/m112-samples.json` holds the samples the model uses. The City 2019 ortho is blank here (outside the city).
- No photos or street images were gathered.
