# H282 Petroleum Way: modeling brief

Anthony Henday Drive (Highway 216) and the Highway 16 W-S ramp over Petroleum Way, 53.5589, -113.3446, at the edge of Edmonton and Strathcona County. Just south of H50 and not part of it. Modelled 2026-12-23, see `HANDOFF-T2.md`. The plan and heights were gathered with H50 on the `bridges-refs` branch (2026-11-09) and split out on 2026-12-23. No photos have been gathered.

## Bridges (Alberta file 77416, in service 2016)

| Alberta | Carries | OSM way | Span (m) | Skew | Clear roadway (m) | Clearance (m) |
| --- | --- | --- | --- | --- | --- | --- |
| 77416-2 N | Henday northbound and a ramp | 318017028, and 445256280 | 29.4 | 0 | 31.4 | 6.5 |
| 77416-3 S | Henday southbound | 377624301 | 29.4 | 0 | 16.9 | 7.2 |
| 77416-4 WS | Highway 16 W-S ramp | 525545899 | 29.9 | 11 deg | 12.9 | 6.1 |

All are single spans of NU (precast concrete) girders. OSM maps the ramp lane 445256280 as its own bridge, but it is on the N deck: the LiDAR shows one surface, OSM draws one outline (`bridge_outlines`), and Alberta's record puts a ramp on this 31.4 m wide structure.

## Levels (2018 LiDAR, CGVD2013)

DSM median along the deck, then DTM median under it: N 678.13 and 671.63 m; S 678.15 and 669.26 m; WS 677.30 and 669.05 m; the ramp lane 677.78 and 677.75 m (the bare-earth model kept this lane as ground, so its DTM is not the road below).

## Still missing

Girder depth and count, abutment details, and photos. The City's 2019 aerial is blank here, so the plan was checked on the LiDAR only.
