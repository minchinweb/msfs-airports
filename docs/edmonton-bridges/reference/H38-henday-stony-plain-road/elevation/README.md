# Elevation (2018 LiDAR, CGVD2013)

Files: `dtm-2018-1m.tif` (bare earth), `dsm-2018-1m.tif` (surface incl. bridges). EPSG:3979, 1 m, float32 metres. Source: NRCan HRDEM `NRCAN-Edmonton_2018-1m` (the `AB-Edmonton-1m` tiles returned empty data for this clip on 2026-11-09). Open Government Licence - Canada. Retrieved 2026-11-09. No river reach in this clip.

DTM at the project centre (53.540, -113.659): 695.26 m. That is the embankment between the two bridge pairs, not natural ground.

DSM is first-return (barriers, traffic add up to about 1 m). "Ground under" is the DTM median along the same centreline, so "rise" is DSM minus DTM, not a clear height.

| Way | Part | Samples | DSM p10 | DSM median | DSM p90 | DTM median | Rise |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 153725870 | n1_henday_nb_over_100_ave | 39 | 693.85 | 694.41 | 694.79 | 686.02 | 8.39 |
| 153725882 | s2_henday_sb_over_100_ave | 40 | 694.18 | 694.68 | 695.12 | 685.81 | 8.87 |
| 174256537 | n2_henday_nb_over_stony_plain | 32 | 696.52 | 696.66 | 696.71 | 688.34 | 8.31 |
| 153725863 | s1_henday_sb_over_stony_plain | 32 | 696.57 | 696.66 | 696.73 | 688.12 | 8.54 |
| 118455920 | nw8_north_to_west_ramp_over_100_ave | 12 | 692.99 | 693.09 | 693.24 | 684.29 | 8.79 |
| 153725858 | se9_south_to_east_ramp_over_stony_plain | 25 | 695.18 | 695.83 | 696.05 | 688.88 | 6.96 |
| 153725859 | ramp_deck_153725859 | 32 | 696.31 | 696.41 | 697.25 | 688.28 | 8.13 |
| 274090930 | ramp_deck_274090930 | 39 | 693.51 | 694.06 | 694.50 | 686.10 | 7.95 |

Henday approach ways (DSM median along the way, which includes the climb): 122128551 686.4 m; 153725865 696.2 m; 174256542 695.9 m; 325101487 687.9 m; 847002323 688.3 m; 847002325 691.0 m; 847002346 695.3 m; 1289834153 686.0 m.

The 2018 surface predates any later resurfacing. Not averaged with the published figures in NOTES.md.
