# Elevation (2018 LiDAR, CGVD2013)

Merged from the `bridges-refs` branch on 2026-12-23. `h50-samples.json` is written by `site_h50.sample()`. The four Petroleum Way rows are H282.

Files: `dtm-2018-1m.tif` (bare earth), `dsm-2018-1m.tif` (surface incl. bridges). EPSG:3979, 1 m, float32 metres. Source: NRCan HRDEM, the 2018 City of Edmonton flight, retrieved 2026-11-09, Open Government Licence - Canada. The flight is split over two COGs here: `AB-Edmonton-1m` covers the west part of this clip and is nodata east of the city limit; `NRCAN-Edmonton_2018-1m` covers the east part and is nodata in the west. Where both are valid they agree (mean difference 0.005 m over 19,000 pixels), so the clips are `AB-Edmonton-1m` filled from `NRCAN-Edmonton_2018-1m` (`fetch-site-data.py` now does this). 99.99 percent of the clip has data. No river reach.

DTM at the project centre (53.568, -113.345): **672.59 m**. Lowest DTM pixel in the clip 609.58 m (not used; no river reach at the interchange).

DSM is first-return. Where one deck passes over another, a 10th to 90th percentile spread shows both levels (the lower deck is under the upper ramp). "Ground under" is the DTM median along the same centreline, so "rise" is DSM minus DTM, not a clear height.

| Way | Part | Samples | DSM p10 | DSM median | DSM p90 | DTM median | Rise |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 375939122 | hn_nbl_over_cpr_cnr_hayter | 47 | 667.83 | 668.13 | 668.18 | 657.37 | 10.76 |
| 103485478 | hs_sbl_over_cpr_cnr_hayter | 40 | 668.00 | 668.13 | 668.16 | 657.25 | 10.88 |
| 984139010 | link_hs_sb_north | 41 | 667.90 | 667.96 | 667.99 | 657.19 | 10.77 |
| 220972750 | hn_nbl_over_yellowhead | 39 | 668.59 | 669.02 | 680.27 | 659.27 | 9.76 |
| 32833848 | hs_sbl_over_yellowhead | 36 | 668.90 | 669.59 | 679.23 | 658.85 | 10.74 |
| 103573720 | link_hn_over_yellowhead | 38 | 668.41 | 668.81 | 680.59 | 659.42 | 9.39 |
| 103485475 | nw1_ramp_over_en_ramp | 21 | 680.66 | 680.89 | 681.06 | 674.74 | 6.15 |
| 103485477 | nw2_ramp_over_henday_yellowhead | 99 | 675.03 | 679.09 | 681.11 | 659.36 | 19.73 |
| 103485473 | se_broadmoor_ramp_over_henday_yellowhead | 136 | 677.06 | 679.75 | 680.64 | 666.46 | 13.29 |
| 496879047 | nw3_ramp_over_hayter_ramp | 19 | 666.96 | 667.94 | 668.92 | 660.93 | 7.01 |
| 103485451 | es_ramp_over_local_road | 26 | 666.51 | 666.75 | 666.83 | 661.73 | 5.02 |
| 103573718 | hn_nbl_over_ws_ramp_cpr | 26 | 679.22 | 679.63 | 679.90 | 669.38 | 10.25 |
| 32832866 | hs_sbl_over_ws_ramp_cpr | 31 | 679.09 | 679.52 | 679.73 | 669.45 | 10.07 |
| 245395445 | nw_ramp_over_ws_ramp_cpr | 31 | 678.51 | 678.93 | 679.24 | 669.44 | 9.49 |
| 318017028 | hn_nbl_over_petroleum_way | 16 | 678.05 | 678.13 | 678.25 | 671.63 | 6.50 |
| 377624301 | hs_sbl_over_petroleum_way | 17 | 678.00 | 678.15 | 678.26 | 669.26 | 8.89 |
| 525545899 | ws_ramp_over_petroleum_way | 15 | 677.10 | 677.30 | 677.48 | 669.05 | 8.25 |
| 445256280 | link_over_petroleum_way | 18 | 677.68 | 677.78 | 677.92 | 677.75 | 0.03 |

Mainline approach ways (DSM median along the way, which includes the climb): 32832554 673.6 m; 82659900 667.9 m; 103485482 667.7 m; 103573724 674.1 m; 367274651 678.9 m; 368769210 679.3 m; 376268943 679.1 m; 377818193 667.5 m; 984139008 668.0 m; 1340863039 678.4 m.

Yellowhead mainline ways: 61013981 668.2 m; 61595685 658.4 m; 64972380 658.3 m; 478369256 655.1 m; 1286178499 661.4 m; 1286192399 661.0 m. Yellowhead runs in a trench about 658 m through the interchange; Henday crosses it at about 669 m and the third-level ramps at about 680 m.

The 2018 surface postdates the 2016 opening. Not averaged with the published figures in NOTES.md.
