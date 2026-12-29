# B269 Catholic Pastoral Centre and the seminary hilltop

Everything on the hilltop between 98 and 101 Avenue NW, west of 84 Street, under one number (William, 2026-12-29). `site_b269.py` has the Pastoral Centre, `hilltop.py` the rest. Coordinates are metres east and north of the Pastoral Centre's origin (53.540737, -113.457878).

| Part (model) | What it is | Plan from | Faces from |
|---|---|---|---|
| `br_b269_st_joseph_seminary` | St. Joseph Seminary, DIALOG, 2010: residence round a garden, chapel, bell tower with a cross | 2019 aerial and 2018 LiDAR (not in OSM) | Architects' elevations and photos, [ArchDaily](https://www.archdaily.com/908153/st-joseph-seminary-dialog) |
| `br_b269_newman_college` | Newman Theological College, 10012 84 Street | OSM 323687269 | The college's own photos (glass and brick). North and west faces assumed. |
| `br_b269_villa_vianney` | Villa Vianney (OSM 1217898937: flat wing, link, old gabled mansion), the building south of it (not in OSM), the old gabled house (323687261), small house, garages, sheds | OSM and the aerial | **Assumed.** Trees hide them from both roads; only the roofs are sourced. |
| `br_b269_garages` | Garages behind the Pastoral Centre, bin fences | OSM | Assumed |

- **Heights** are the 2018 LiDAR's, about 1 m. The bell tower is 15.2 m, the cross about 21 m (LiDAR's highest return is 18.9 m; the cross is thin).
- **Fences, not buildings:** OSM 323687295, 323687365 and 323687322 are fences round garbage bins (William). They are drawn as open board fences; 323687322 was given as "maybe".
- The low building at the south edge (323687340, "Grounds Maintenance") is about 2 m high with a brown top, so it is drawn as earth-covered. Its use is not known.
- `street/` has only 98 Avenue frames, which show the hillside and none of the buildings.
- **Seen in the sim 2026-12-29:** every part stands on the ground and matches the aerial from above. The chapel's south side is clear glass with stone pointed arches inside (William); the arches are drawn just behind the window frames.
