# Tier 1 models: what was built, from what, and what is assumed

Written 2026-10-14. These are the first models in `scenery-edmonton-bridges` (version 0.2.0): the whole of `PRIORITY.md` section 1, the downtown valley. Built, compiled with `build.bat bridges` (exit 0, `_RPTErrors.xml` empty). **Not yet seen in the sim.** Every model was checked against the 2019 orthophoto (plan overlay) and a software preview, not against the sim.

## How it is made

- Below, `tools/` means `scenery-alberta-vfr/tools/bridges/` (moved there 2026-12-30), except where a line names a docs folder.
- Generator: `scenery-alberta-vfr/tools/bridges/gen_bridges.py [site ...] [--preview DIR]`. One module per site (`site_r306.py` ...) built on `bridgelib.py`, which reuses the CYXD generator's `Mesh` and palette (`airport-cyxd/tools/gen_buildings.py`) and appends 22 swatches (black/dark brown-grey steel, rust, sage green, concrete, asphalt, copper green, Dawson blue, glass and so on) after the 32 CYXD ones. Flat colour, no textures, one palette PNG (`modelLib/texture/bridge_palette.png`).
- Geometry comes from the OSM ways in each `reference/<site>/geometry.json`, the 2018 LiDAR figures (`MEASUREMENTS.md`, `data/measurements.json`, each `elevation/profiles.csv`) and the dimensions in each `NOTES.md`. Nothing is traced by eye except where this file says so.
- Frame: east / up / north metres around the model origin, mirrored once at the end (the sim places model +X to the west), heading 0. y = 0 is the **site datum**, placed at an absolute altitude (`altitudeIsAgl="FALSE"`, `snapToGround="FALSE"`). For the river bridges the datum is the 2018 LiDAR river surface at that reach. It is CGVD2013 and has **not** been checked against the sim (`BLOCKERS.md` section 4).
- A glTF holds at most 65,535 vertices here, so big bridges are split into chunks placed at the same point (the High Level is two).
- Placements are cached in `tools/bridges/placements.json` and written between the BEGIN/END markers of `PackageSources/edmonton-bridges/Scenery/edmonton-bridges.xml`.
- Checks: `tools/bridges/overlay.py <site> <reference folder> out.png [crop_m]` draws the plan over the 2019 orthophoto (the aerials are gitignored; `fetch-site-data.py` regenerates them). `--preview` renders three painter's-algorithm views per model; the preview mis-sorts big triangles, so a stray wedge in it is not a model fault.
- Build gotchas: `tools/bridges/make_layout.py` writes `Packages/<pkg>/layout.json` when `build.bat` closes `fspackagetool` before the tool has written it (it did, for this package). If `build.bat` reports "NO BUILD", kill `gamingservicesui` and `gamelaunchhelper` first (the leftover launch dialog from the previous run).

## Models

| Code | Model | Origin lat, lon | Datum alt m |
| --- | --- | --- | --- |
| R306 | `br_r306_high_level` (x2 chunks) | 53.529261, -113.511572 | 614.91 |
| R305 | `br_r305_menzies` | 53.529747, -113.512454 | 614.92 |
| R307 | `br_r307_walterdale` | 53.528383, -113.501700 | 614.21 |
| R311 | `br_r311_dawson` | 53.548739, -113.467197 | 612.83 |
| R309 | `br_r309_low_level` | 53.537959, -113.486669 | 613.74 |
| R308 | `br_r308_james_macdonald` | 53.535781, -113.488533 | 613.73 |
| R310 | `br_r310_tawatina` | 53.539450, -113.477140 | 613.26 |
| N258 | `br_n258_grierson` | 53.538564, -113.488789 | 613.74 |
| N259 | `br_n259_rossdale` | 53.537724, -113.493132 | 613.74 |
| N260 | `br_n260_scona_connors` | 53.536406, -113.484159 | 613.66 |
| F256 | `br_f256_funicular` | 53.539305, -113.487472 | 637.74 (the footbridge deck) |
| V257 | `br_v257_riverboat` | 53.539620, -113.481959 | 613.66 (water) |
| B255 | `br_b255_hotel_macdonald` | 53.540305, -113.489500 | 666.83 (ground) |
| P152 | `br_p152_muttart_stop` | 53.536424, -113.479491 | 621.94 (rail top) |
| B254 | `br_b254_muttart_conservatory` | 53.535216, -113.477286 | 627.90 (ground at the ring) |
| R316 | `br_r316_beverly` | 53.570941, -113.373183 | 610.00 |
| R317 | `br_r317_clover_bar` | 53.572051, -113.371974 | 610.00 |
| R318 | `br_r318_clover_bar_railway` | 53.573075, -113.370999 | 610.00 |
| R302 | `br_r302_quesnell` (x2 chunks) | 53.506262, -113.566653 | 618.30 |
| W337 | `br_w337_fox_drive` | 53.503135, -113.560877 | 618.30 |
| Y86 | `br_y86_bremner` | 53.570200, -113.246100 | 670.00 |
| H52 | `br_h52_sherwood_park` (2 chunks) | 53.513000, -113.344000 | 700.00 |
| H39 | `br_h39_henday_yellowhead` (2 chunks) | 53.574000, -113.662000 | 680.00 |
| H38 | `br_h38_henday_stony_plain` | 53.540000, -113.659000 | 680.00 |
| H282 | `br_h282_henday_petroleum_way` | 53.558700, -113.344400 | 665.00 |
| H281 | `br_h281_henday_34_avenue` | 53.465200, -113.344100 | 727.00 |
| H51 | `br_h51_henday_baseline_road` | 53.540400, -113.342700 | 685.00 |
| H49 | `br_h49_henday_aurum_road` | 53.587200, -113.345300 | 640.00 |
| H48 | `br_h48_henday_153_avenue` | 53.617200, -113.359300 | 645.00 |
| H47 | `br_h47_henday_cn_victoria_trail` | 53.627200, -113.375200 | 650.00 |
| H47 | `br_h47_henday_manning_drive` | 53.634500, -113.394300 | 660.00 |
| S104 | `br_s104_mill_creek` | 53.518030, -113.473380 | 642.00 |
| S105 | `br_s105_50_street` | 53.514340, -113.418440 | 666.00 |
| S106 | `br_s106_argyll_flyover` | 53.515960, -113.431130 | 664.00 |
| S107 | `br_s107_17_street` | 53.517150, -113.369130 | 690.00 |
| S344 | `br_s344_cpkc_freeway` | 53.514810, -113.424820 | 664.00 |
| S345 | `br_s345_34_street_cn` | 53.517130, -113.390100 | 674.00 |
| Z126 | `br_z126_50_street_rail` | 53.518130, -113.418480 | 670.00 |
| H50 | `br_h50_henday_yellowhead_east` (3 chunks) | 53.570000, -113.345000 | 660.00 |
| Y82 | `br_y82_yellowhead_17_street` | 53.570000, -113.363100 | 640.00 |
| Y83 | `br_y83_yellowhead_broadmoor` (2 chunks) | 53.570000, -113.328000 | 660.00 |
| Y84 | `br_y84_yellowhead_sherwood_drive` | 53.570300, -113.295400 | 660.00 |
| Y85 | `br_y85_yellowhead_clover_bar_road` | 53.570000, -113.271000 | 660.00 |
| Y69 | `br_y69_yellowhead_cn_164_street` | 53.5760, -113.6044 | 673.00 |
| Y73 | `br_y73_yellowhead_cn_121_street` | 53.5807, -113.5306 | 665.00 |
| Y78 | `br_y78_yellowhead_santa_rosa` | 53.5784, -113.4490 | 652.00 |
| Y66 | `br_y66_184_street_cn` | 53.5699, -113.6401 | 682.00 |
| Y80 | `br_y80_cn_50_street` | 53.5835, -113.4183 | 651.00 |
| R323 | `br_r323_vinca` | 53.887701, -112.973739 | 588.55 |
| R322 | `br_r322_cn_scotford` | 53.761261, -113.170990 | 596.60 |
| W343 | `br_w343_whitemud_17_street` | 53.482200, -113.366400 | 708.00 |
| Y87 | `br_y87_yellowhead_highway_824` | 53.570000, -113.147900 | 697.00 |
| D115 | `br_d115_highway_28_28a` | 53.844300, -113.322000 | 650.00 |
| R304 | `br_r304_groat` | 53.536826, -113.538839 | 616.31 |
| G347 | `br_g347_victoria_park` | 53.539926, -113.538096 | 626.20 |
| G116 | `br_g116_mayfair` | 53.532200, -113.538120 | 628.40 |
| G117 | `br_g117_102_avenue` | 53.543010, -113.540331 | 638.90 |
| Z125 | `br_z125_wellington` | 53.543048, -113.548035 | 653.00 |
| T133 | `br_t133_stony_plain` | 53.547849, -113.545925 | 656.20 |
| G119 | `br_g119_107_avenue` | 53.550984, -113.549755 | 661.40 |
| H40 | `br_h40_henday_ray_gibbon_drive` | 53.591400, -113.646200 | 678.00 |
| H41 | `br_h41_henday_137_avenue` | 53.600600, -113.630000 | 678.00 |
| H42 | `br_h42_henday_st_albert_trail` | 53.617000, -113.600600 | 679.00 |
| H43 | `br_h43_henday_campbell_road` | 53.631000, -113.571000 | 682.00 |
| H44 | `br_h44_henday_127_street` | 53.639100, -113.545300 | 682.00 |
| H45 | `br_h45_henday_97_street` | 53.646900, -113.491400 | 683.00 |
| D114 | `br_d114_highway_28_195_avenue` | 53.657900, -113.498600 | 685.00 |
| H46 | `br_h46_henday_66_street` | 53.646400, -113.439000 | 678.00 |
| Q102 | `br_q102_highway_2_highway_37` | 53.716200, -113.640000 | 690.00 |
| Q346 | `br_q346_highway_37_sturgeon_river` | 53.715870, -113.553260 | 649.20 |
| Q103 | `br_q103_highway_2_highway_642` | 53.801800, -113.661200 | 699.00 |
| H348 | `br_h348_henday_170_street` | 53.608900, -113.615000 | 684.00 |
| Q349 | `br_q349_highway_2_cn_morinville` | 53.796500, -113.661200 | 702.00 |
| H350 | `br_h350_henday_82_street` | 53.647000, -113.467400 | 684.00 |
| B378 | `br_b378_cement_plant` | 53.580000, -113.601000 | 680.30 |
| R298, R299 | `br_r298_henday_southwest_river` | 53.459800, -113.615300 | 621.50 |
| H36 | `br_h36_henday_whitemud_west` | 53.514100, -113.658500 | 682.00 |
| W333 | `br_w333_whitemud_178_street` | 53.512100, -113.630000 | 669.00 |
| W334 | `br_w334_whitemud_170_street` | 53.512200, -113.615300 | 665.00 |
| W335 | `br_w335_whitemud_159_street` | 53.512000, -113.596700 | 663.00 |
| W336 | `br_w336_whitemud_156_street` | 53.512000, -113.590400 | 665.00 |
| W338 | `br_w338_whitemud_53_avenue` | 53.490400, -113.572000 | 663.00 |
| W339 | `br_w339_whitemud_rainbow_valley` | 53.482700, -113.554700 | 624.00 |
| W340 | `br_w340_whitemud_calgary_trail` | 53.480500, -113.494300 | 663.00 |
| W341, T128 | `br_w341_whitemud_66_street` | 53.485200, -113.442600 | 686.00 |
| W342 | `br_w342_whitemud_50_street` | 53.487300, -113.418200 | 677.00 |
| W379 | `br_w379_whitemud_184_street_footbridge` | 53.512200, -113.639200 | 679.00 |
| W380 | `br_w380_whitemud_arrowhead_footbridge` | 53.512100, -113.621000 | 671.00 |
| W381 | `br_w381_whitemud_167_street_footbridge` | 53.512100, -113.610400 | 670.00 |
| W382 | `br_w382_whitemud_163_street_footbridge` | 53.512000, -113.603600 | 668.00 |
| W383 | `br_w383_whitemud_149_street` | 53.512300, -113.579200 | 659.00 |
| W384 | `br_w384_whitemud_laurier_footbridge` | 53.510600, -113.568800 | 646.00 |
| W385 | `br_w385_whitemud_terwillegar_drive` | 53.482500, -113.570300 | 664.00 |
| W386 | `br_w386_whitemud_122_street` | 53.483100, -113.541200 | 658.00 |
| W387 | `br_w387_whitemud_45_avenue_footbridge` | 53.483100, -113.523900 | 667.00 |
| W388, T129 | `br_w388_whitemud_111_street` | 53.482800, -113.516700 | 664.00 |
| W389 | `br_w389_whitemud_106_street` | 53.481200, -113.504300 | 663.00 |
| W390 | `br_w390_whitemud_99_street` | 53.480400, -113.486100 | 665.00 |
| W391 | `br_w391_whitemud_97_street` | 53.480900, -113.479400 | 670.00 |
| W392 | `br_w392_whitemud_91_street` | 53.482900, -113.466900 | 672.00 |
| W393 | `br_w393_whitemud_86_street` | 53.484900, -113.453300 | 683.00 |
| W394 | `br_w394_whitemud_34_street` | 53.487200, -113.393800 | 689.00 |
| W395 | `br_w395_whitemud_cpkc` | 53.480400, -113.490700 | 663.00 |
| Q96 | `br_q96_qe2_airport_road` | 53.308800, -113.548900 | 718.00 |
| R297 | `br_r297_devon` | 53.370200, -113.752200 | 632.60 |
| H33 | `br_h33_henday_wedgewood_creek` | 53.470900, -113.647200 | 656.00 |
| H29 | `br_h29_henday_111_street` | 53.434700, -113.519500 | 684.00 |
| H31 | `br_h31_henday_terwillegar_drive` | 53.444200, -113.600200 | 683.00 |
| H32 | `br_h32_henday_184_street` | 53.466600, -113.631500 | 681.00 |
| H34 | `br_h34_henday_lessard_road` | 53.480000, -113.658400 | 689.00 |
| H35 | `br_h35_henday_callingwood_road` | 53.494300, -113.659100 | 690.00 |
| H55 | `br_h55_henday_17_street` | 53.438500, -113.369000 | 727.00 |
| H56 | `br_h56_henday_50_street` | 53.435600, -113.418000 | 711.00 |
| H57 | `br_h57_henday_91_street` | 53.437500, -113.466800 | 681.00 |
| H283 | `br_h283_henday_34_street` | 53.435500, -113.394300 | 719.00 |
| Q97 | `br_q97_qe2_highway_19` | 53.337900, -113.548900 | 713.00 |
| Q100 | `br_q100_ellerslie_road` | 53.424800, -113.493100 | 681.00 |
| Q101 | `br_q101_23_avenue` | 53.453900, -113.492100 | 678.00 |
| Q396 | `br_q396_19_avenue_flyover` | 53.449700, -113.492700 | 680.00 |
| Q94 | `br_q94_qe2_leduc` | 53.261300, -113.562800 | 729.00 |
| Q99 | `br_q99_qe2_41_avenue_sw` | 53.396400, -113.510200 | 686.00 |
| R303 | `br_r303_hawrelak_footbridge` | 53.522700, -113.546900 | 617.30 |
| R300 | `br_r300_terwillegar_park_footbridge` | 53.481200, -113.598200 | 619.80 |
| R301 | `br_r301_fort_edmonton_footbridge` | 53.495300, -113.590400 | 619.00 |
| R313 | `br_r313_capilano_footbridge` | 53.563300, -113.419300 | 611.50 |
| R314 | `br_r314_ainsworth_dyer_footbridge` | 53.555000, -113.398300 | 611.10 |
| R315 | `br_r315_rundle_park_footbridge` | 53.563100, -113.379400 | 610.30 |
| Y64 | `br_y64_highway_16_winterburn` | 53.570300, -113.689100 | 696.00 |
| A111 | `br_a111_highway_16a_winterburn` | 53.541200, -113.688700 | 696.00 |
| Y63 | `br_y63_highway_16_highway_60` | 53.569800, -113.763300 | 675.00 |
| A110 | `br_a110_highway_16a_highway_60` | 53.541300, -113.762600 | 710.00 |
| Y62 | `br_y62_highway_16_highway_44` | 53.570300, -113.809100 | 666.00 |
| A109 | `br_a109_highway_16a_railway` | 53.543400, -113.834700 | 700.00 |
| Y61 | `br_y61_highway_16_century_road` | 53.569700, -113.885400 | 668.00 |
| Y60 | `br_y60_highway_16_jennifer_heil_way` | 53.569600, -113.933800 | 674.00 |
| Y59 | `br_y59_highway_16_highway_779` | 53.569700, -114.000300 | 698.00 |
| A108 | `br_a108_highway_16a_highway_779` | 53.541200, -114.001900 | 701.00 |
| Y58 | `br_y58_highway_16_highway_43` | 53.570200, -114.221400 | 724.00 |
| Q92 | `br_q92_highway_2_township_490` | 53.192200, -113.598200 | 748.00 |
| M351 | `br_m351_highway_15_railway` | 53.652900, -113.380900 | 655.00 |
| L355 | `br_l355_highway_21_railway` | 53.604500, -113.245700 | 652.00 |
| D357 | `br_d357_highway_825_sturgeon_river` | 53.787200, -113.223300 | 609.00 |
| Q358 | `br_q358_st_albert_trail_sturgeon_river` | 53.636800, -113.623900 | 651.00 |
| Q359 | `br_q359_st_albert_trail_churchill` | 53.632100, -113.622400 | 663.00 |
| Z361 | `br_z361_ray_gibbon_drive_sturgeon_river` | 53.619600, -113.657000 | 651.00 |
| Z362 | `br_z362_boudreau_road_sturgeon_river` | 53.647500, -113.613800 | 651.00 |
| Z368 | `br_z368_victoria_trail_kennedale` | 53.585900, -113.384500 | 620.00 |
| Z369 | `br_z369_137_avenue_railway` | 53.597800, -113.417900 | 651.00 |
| Z370 | `br_z370_50_street_railway` | 53.600100, -113.414400 | 652.00 |
| T130 | `br_t130_118_avenue_lrt` | 53.570500, -113.458500 | 652.00 |
| M352 | `br_m352_highway_15_cn` | 53.710600, -113.242500 | 618.00 |
| Q353 | `br_q353_highway_37_cn` | 53.714800, -113.558100 | 665.00 |
| D354 | `br_d354_highway_28a_cn` | 53.837700, -113.322200 | 645.00 |
| Z367 | `br_z367_victoria_trail_cn` | 53.576000, -113.382900 | 643.00 |
| Z371 | `br_z371_fort_road_cn` | 53.583500, -113.446900 | 654.00 |
| Z374 | `br_z374_82_street_cn` | 53.583600, -113.467300 | 661.00 |
| Z377 | `br_z377_137_avenue_cn` | 53.599400, -113.565400 | 676.00 |
| L416 | `br_l416_cn_highway_21` | 53.565500, -113.246800 | 676.00 |
| Z417 | `br_z417_cn_range_road_225` | 53.554000, -113.222500 | 684.00 |
| Z418 | `br_z418_cn_township_road_530` | 53.541500, -113.131400 | 712.00 |
| Z419 | `br_z419_ardrossan_main_street` | 53.552800, -113.140700 | 703.00 |
| Y420 | `br_y420_cn_highway_16_bremner` | 53.570500, -113.256100 | 670.00 |
| Z421 | `br_z421_cn_97_street` | 53.583600, -113.492000 | 664.00 |
| Z422 | `br_z422_range_road_231_cn` | 53.574500, -113.268600 | 670.00 |
| Z423 | `br_z423_range_road_224_cn` | 53.555500, -113.197000 | 697.00 |
| Z424 | `br_z424_baseline_road_cn` | 53.541100, -113.380300 | 666.00 |
| Z425 | `br_z425_cn_astotin_creek` | 53.765900, -113.073000 | 625.00 |
| M427 | `br_m427_beaverhill_creek` | 53.682500, -112.585000 | 662.00 |
| Z428 | `br_z428_cn_irvine_creek` | 53.371700, -113.286700 | 742.00 |
| Z429 | `br_z429_cn_northwest_of_camrose` | 53.071200, -112.864400 | 735.00 |
| Z430 | `br_z430_cn_north_of_camrose` | 53.060400, -112.836300 | 730.00 |
| Z431 | `br_z431_cn_48_avenue_camrose` | 53.018000, -112.812200 | 736.00 |
| Z432 | `br_z432_cn_50_street_camrose` | 53.007700, -112.822100 | 730.00 |
| Z433 | `br_z433_camrose_drive` | 52.998500, -112.832700 | 714.00 |
| Z434 | `br_z434_cn_stoney_creek_1` | 52.990000, -112.837100 | 710.00 |
| Z435 | `br_z435_cn_stoney_creek_2` | 52.986400, -112.839200 | 713.00 |
| Z436 | `br_z436_cn_stoney_creek_3` | 52.971800, -112.849900 | 695.00 |
| Z437 | `br_z437_cn_stoney_creek_4` | 52.965800, -112.856300 | 692.00 |
| Z438 | `br_z438_cn_stoney_creek_5` | 52.959700, -112.858600 | 691.00 |
| Z439 | `br_z439_cn_stoney_creek_6` | 52.956000, -112.864200 | 687.00 |
| Z440 | `br_z440_cpkc_gwynne_west` | 52.986573, -113.218607 | on the ground |
| Z441 | `br_z441_cpkc_gwynne_east` | 52.985635, -113.208757 | on the ground |
| Z442 | `br_z442_highway_13_bittern_lake` | 53.005832, -113.067858 | on the ground |
| Z443 | `br_z443_cpkc_63_avenue` | 53.499900, -113.491400 | 666.00 |
| Z444 | `br_z444_cpkc_13_avenue` | 53.441400, -113.486200 | 673.00 |
| Z445 | `br_z445_cpkc_blackmud_creek` | 53.379600, -113.519200 | 686.00 |
| Z446 | `br_z446_cpkc_pipestone_creek` | 53.079200, -113.465500 | 738.00 |
| Z447 | `br_z447_cpkc_bigstone_creek` | 53.038500, -113.435700 | 748.00 |
| Z448 | `br_z448_highway_13_wetaskiwin` | 52.988908, -113.381490 | on the ground |
| Z449 | `br_z449_cpkc_whitemud_creek` | 53.257700, -113.649800 | 706.00 |
| Z450 | `br_z450_cpkc_east_of_calmar` | 53.257700, -113.667900 | 712.00 |
| Z451 | `br_z451_cpkc_conjuring_creek` | 53.257500, -113.827700 | 720.00 |
| Z452 | `br_z452_cpkc_west_of_calmar` | 53.257500, -113.836100 | 723.00 |
| Z454 | `br_z454_sunnybrook_creek` | 53.182766, -114.239635 | on the ground |
| Z455 | `br_z455_former_railway_breton` | 53.155450, -114.410327 | on the ground |
| Z456 | `br_z456_cn_127_street` | 53.583600, -113.541200 | 666.00 |
| Z457 | `br_z457_cn_st_albert_trail` | 53.583600, -113.558900 | 668.00 |
| H458 | `br_h458_cn_anthony_henday` | 53.565200, -113.660600 | 677.00 |
| Z459 | `br_z459_highway_770_carvel` | 53.529800, -114.219300 | 747.00 |
| Z460 | `br_z460_cn_mink_creek` | 53.526456, -114.362604 | on the ground |
| Z461 | `br_z461_cn_wabamun_east` | 53.553300, -114.451200 | 722.00 |
| Z462 | `br_z462_cn_wabamun_west` | 53.555200, -114.453900 | 722.00 |
| Z463 | `br_z463_cn_51_avenue_wabamun` | 53.556700, -114.484800 | 723.00 |
| Z464 | `br_z464_cn_sundance_spur` | 53.494814, -114.532586 | on the ground |
| Z465 | `br_z465_highway_759_seba_beach` | 53.577700, -114.738600 | 750.00 |
| Z466 | `br_z466_cn_sturgeon_river` | 53.657600, -113.761800 | 656.00 |
| Z467 | `br_z467_cn_st_albert` | 53.612800, -113.642200 | 663.00 |
| Z468 | `br_z468_baseline_road_cpkc` | 53.541200, -113.373400 | 672.00 |
| Z469 | `br_z469_cn_township_road_542a` | 53.670600, -113.570700 | 674.00 |
| Z470 | `br_z470_cn_crozier_west` | 53.684200, -113.540900 | 660.00 |
| Z471 | `br_z471_cn_crozier_avenue` | 53.687000, -113.533000 | 661.00 |
| Z472 | `br_z472_cn_sturgeon_river_trestle_ridge` | 53.701400, -113.536700 | 648.00 |
| Z473 | `br_z473_cpkc_pointe_aux_pins_creek` | 53.616300, -113.230200 | 630.00 |
| Z474 | `br_z474_cpkc_ross_creek` | 53.676800, -113.131300 | 634.00 |
| Z475 | `br_z475_cn_fort_saskatchewan_spur` | 53.716400, -113.189100 | 618.00 |
| Z476 | `br_z476_cn_sturgeon_river_gibbons` | 53.851000, -113.301400 | 622.00 |
| Z477 | `br_z477_cn_township_road_564` | 53.861800, -113.304800 | 640.00 |
| Z478 | `br_z478_cn_redwater_river_south` | 53.977500, -113.122300 | 601.00 |
| Z479 | `br_z479_cn_redwater_river_north` | 53.980200, -113.122900 | 601.00 |
| Z480 | `br_z480_cn_athabasca_spur` | 53.873900, -113.638400 | 696.00 |
| Z481 | `br_z481_cn_bruderheim_east` | 53.768300, -112.814000 | 645.00 |
| Z482 | `br_z482_cn_bruderheim_west` | 53.771100, -112.821400 | 645.00 |
| Z483 | `br_z483_highway_43_onoway` | 53.702700, -114.222200 | 716.00 |
| Z484 | `br_z484_cn_onoway_east_1` | 53.708700, -114.042900 | 681.00 |
| Z485 | `br_z485_cn_kilini_creek` | 53.699400, -114.123300 | 684.00 |
| Z486 | `br_z486_cn_sturgeon_river_gunn` | 53.717100, -114.283400 | 715.00 |
| Z487 | `br_z487_cn_onoway_east_2` | 53.708100, -113.971900 | 676.00 |
| Z488 | `br_z488_cn_onoway_west` | 53.704000, -114.242100 | 712.00 |
| Z489 | `br_z489_cn_cherhill` | 53.824900, -114.711000 | 716.00 |
| Z490 | `br_z490_cn_pembina_river_sangudo` | 53.888200, -114.915900 | 656.00 |
| Z491 | `br_z491_cn_sangudo_trestle_1` | 53.887400, -114.927700 | 674.00 |
| Z492 | `br_z492_cn_sangudo_trestle_2` | 53.888000, -114.935500 | 673.00 |
| Z493 | `br_z493_cn_sangudo_3` | 53.887600, -114.948600 | 680.00 |
| Z494 | `br_z494_cn_sangudo_4` | 53.886300, -114.964100 | 686.00 |
| Z495 | `br_z495_cn_sangudo_5` | 53.887900, -114.973100 | 691.00 |
| Z496 | `br_z496_cn_rochfort_bridge` | 53.903900, -115.020500 | 663.00 |
| Z497 | `br_z497_cn_mayerthorpe_east` | 53.937500, -115.077700 | 680.00 |
| Z498 | `br_z498_cn_range_road_83` | 53.947600, -115.117500 | 698.00 |
| Z499 | `br_z499_cn_little_paddle_river` | 53.959800, -115.150800 | 690.00 |
| Z500 | `br_z500_cn_sangudo_subdivision_north` | 54.021300, -115.247700 | 724.00 |
| Z501 | `br_z501_cn_magnolia` | 53.592000, -114.858500 | 731.00 |
| Z502 | `br_z502_cn_east_of_entwistle` | 53.599600, -114.956100 | 761.00 |
| Z503 | `br_z503_cn_pembina_river_entwistle` | 53.592900, -115.002200 | 713.00 |
| Z504 | `br_z504_cn_lakeshore_road` | 53.573000, -114.619300 | 724.00 |
| Z505 | `br_z505_cn_wildwood` | 53.605500, -115.270300 | 786.00 |
| Z506 | `br_z506_highway_16a_entwistle` | 53.591300, -114.990100 | 780.00 |
| Z507 | `br_z507_range_road_75a_evansburg` | 53.594900, -115.021400 | 780.00 |
| Z509 to Z779 | the model names, centres and records are in `tools/plain_bridges.json` and `plain-bridges.md` | | |
| Q360 | `br_q360_st_albert_footbridge` | 53.642500, -113.625600 | 656.00 |
| Z363 | `br_z363_childrens_bridge` | 53.632200, -113.631700 | 651.00 |
| Z364 | `br_z364_berrymore_footbridge` | 53.641600, -113.619900 | 651.00 |
| Z365 | `br_z365_braeside_footbridge` | 53.642000, -113.609200 | 665.00 |
| Z366 | `br_z366_otter_crescent_footbridge` | 53.651800, -113.604300 | 651.00 |
| R291 | `br_r291_rocky_mountain_house_highway_11` | 52.410000, -114.954200 | 946.00 |
| R293 | `br_r293_rocky_mountain_house_highway_11a` | 52.376400, -114.939900 | 954.00 |
| R324 | `br_r324_waskatenau_highway_831` | 54.058800, -112.780200 | 575.00 |
| R329 | `br_r329_elk_point_highway_41` | 53.861500, -110.898000 | 522.00 |
| D356 | `br_d356_highway_643_sturgeon_river` | 53.832900, -113.283000 | 620.00 |
| R330 | `br_r330_heinsburg_highway_893` | 53.771400, -110.533300 | 507.00 |
| R332 | `br_r332_onion_lake_highway_17` | 53.603700, -110.011000 | 498.00 |
| R331 | `br_r331_marwayne_highway_897` | 53.660300, -110.336800 | 507.00 |
| Z372 | `br_z372_cn_over_lrt` | 53.584900, -113.438000 | 649.00 |
| Z373 | `br_z373_66_street_cn` | 53.583500, -113.442900 | 653.00 |
| T135 | `br_t135_henday_lrt` | 53.434803, -113.524926 | 680.00 |
| T131 | `br_t131_87_avenue_1` to `_3` | 53.5205, -113.6200 | 670.00 |
| H37, T132 | `br_h37_henday_87_avenue` | 53.5228, -113.6592 | 688.00 |
| Y71 | `br_y71_yellowhead_st_albert_trail` | 53.5811, -113.5570 | 666.00 |
| Y70 | `br_y70_yellowhead_156_street` | 53.5798, -113.5910 | 674.00 |
| Y68 | `br_y68_yellowhead_170_street` | 53.5742, -113.6153 | 675.00 |
| Y67 | `br_y67_yellowhead_178_street` | 53.5719, -113.6312 | 678.00 |
| Y65 | `br_y65_yellowhead_184_street` | 53.5727, -113.6393 | 679.00 |
| Y75 | `br_y75_yellowhead_97_street` | 53.5814, -113.4921 | 660.00 |
| Y76 | `br_y76_yellowhead_82_street` | 53.5822, -113.4673 | 657.50 |
| Y77 | `br_y77_yellowhead_gretzky` | 53.5806, -113.4530 | 654.00 |
| Y79 | `br_y79_yellowhead_50_street` | 53.5824, -113.4183 | 655.00 |
| Y81 | `br_y81_yellowhead_victoria_trail` | 53.5748, -113.3836 | 648.00 |

## Sourced and assumed, per model

- **R306 High Level.** Sourced: all 28 span stations and the six tower and three low bent heights from the 1914 plate (`R306-high-level/NOTES.md`), scaled by 777.24/780.03 to the documented length; truss depth 15.24 m; rail deck base 47.55 m above the river (LiDAR 47.54); river piers 25 to 22 at the plate's head height (29.5 m above the river); axis fitted to the first two road nodes, 19 m past each end. The plan matches the aerial, and the river pier caps sit on the pier tips in the photo. Assumed: truss lines at plus or minus 6.0 m, chord and member sizes, pier plan (11 m across, nose both ends), the lower road 5.84 m below the rail deck, the rail deck ending after bent 9/8, catenary poles every 24 m. Colour is dark brown-grey (street frame). **The sim has the valley wall here as a solid ridge, so the terrain under the span needs lowering or cutting (William).**
- **R305 Menzies.** Sourced: both track ways (axis midway between them, curved), deck top 638.0 m (LiDAR 638.2 rail top), box 4.5 m deep, 530 m seven-span box, walkway way (294 m, so the three river spans are about 98 m each). Assumed: the other four box spans (55, 63, 63, 55), the slab spans at the abutments, pier stations, deck width 9.6 m, lollipop column size, no tunnel portals beyond a dark head wall.
- **R307 Walterdale.** Sourced: 206 m rib span, 230 m deck between joints at 14 and 246 m, 16 hangers per plane from 49 to 204 m, ribs lean about 13.5 degrees, rib crown 52.8 m and 40 m above the roadway, deck 14.7 m, east path from its own mapped way. Assumed: rib plane spacing (9.0 m at the deck, 0.9 m at the crown), parabolic rib shape, eight struts, deck widths, concrete leg sizes.
- **R311 Dawson.** Sourced: five spans 43.3 x 3, 76.2, 30.5 m, piers at 44.5, 87.9, 131.1 and 207.0 m (aerial), camelback and Pennsylvania span types, 8.1 m roadway, 2.65 m sidewalks, steel-blue paint. Assumed: truss depth (8.4, 12.4 and 6.4 m), pier size and height, deck 17.9 m above the river.
- **R309 Low Level.** Sourced: four 53 m spans, 7-panel Pratt, piers at 52.4, 105.3, 158.4 m (aerial), truss lines 7.925 m apart, outer sidewalk with lattice rail on each bridge, two colours (sage green east, rust-brown west). Assumed: truss depth 9 m, pier plan, deck 17.0 m, which colour is which span.
- **R308 James MacDonald.** Sourced: both carriageway ways, 11.1 m slabs, parapet with tan open rail, twin-arm lamps, haunched girders. **Assumed: five equal spans (pier stations are not published), girder depths 1.9 and 3.4 m, pier shapes.**
- **R310 Tawatina and the ramp.** Sourced: 100 / 110 / 50 m river spans (the pier stations match the two river cofferdams in the 2019 aerial), 3.5 m by 11 m box, two pylons 30 m above the deck with seven stays per side per leg at 17.4 to 26.2 degrees, path under the box, park spans about 40 m, ramp at 5.6 percent down to the platform level. **The levels are assumed**: the LiDAR predates the bridge. Rail top 18.6 m above the river (632.0 m) over the water, falling 2 percent to 98 Avenue, then 5.6 percent to 8.68 m (621.94 m at the stop). Chosen to meet the published clearances (navigation window, 5.5 m over 98 Avenue), not measured.
- **P152 Muttart stop.** Sourced: both platform rings (104 m long, 11.5 m apart), the line direction. Assumed: platform width 3.5 m, canopy (40 m glass roof, 3.3 m high), track spacing, level.
- **B254 Muttart Conservatory.** Sourced: pyramid apex positions and tops (DSM peaks), floor-to-apex heights 24 and 18 m, floor areas 660 and 381 m2 as square bases turned 45 degrees (matches the aerial), support-house ring. Assumed: square bases, berm, six gabled houses of 4.5 m eave. Glass is opaque.
- **B255 Hotel Macdonald.** Sourced: the 34-point outline, ground 666.83 m, tallest point 48.1 m, second 45.3 m. Assumed: eave 27 m, ridge 37 m, a simple hip roof, the lower turrets, window bands. No drawings; it is a massing model, not a faithful chateau.
- **F256 funicular and footbridge.** Sourced: the track way, 24.6 m drop, urban stair ways, footbridge way, spans (50 m main, 19 m lookout), timber-clad sides, one round pier, glass elevator shaft. Assumed: cabin position and size, canopy, stair width, pier and shaft heights.
- **V257 Edmonton Riverboat.** Sourced: 51.8 x 12.0 m, outline orientation, bow west, colours. Assumed: all deck heights.
- **N258, N259, N260.** Sourced: ways, raised runs and deck lines from the LiDAR, widths (N258 11.5 m, N259 13.0 m), parapet types. Assumed: girder depths 1.5 to 1.7 m, a centre column at N258, abutments only at N259, the N260 deck widths (several decks were merged in the LiDAR width).

- **R316 Beverly, R317 Clover Bar, R318 Clover Bar Railway (Tier 2, the Bridges checkpoint, 2026-10-15).** Helpers in `tools/t2lib.py`, LiDAR profiles from `tools/lidar_pil.py` (Pillow only; `profiles.csv` did not exist for these sites). One common datum, 610.00 m, for all three (the clips give 610.14, 610.07 and 609.84). Sourced: axes and deck footprints from the OSM ways and outlines, deck and rail levels from the 2018 LiDAR (R316 22.1 to 23.0 m, R317 22.5 to 25.3 m, R318 rail top 41.5 m above the datum), three lanes each, R318 single track and length 504 m, 29 m approach piers, blue steel railing (2011 photograph). Assumed: **every pier station and shape on the two highway decks** (R316 read from the 2015 photograph, R317 copied as fractions because the far deck is hidden behind R316), girder depths 3.0 and 2.8 m, which carriageway carries which name, R318 truss depth 14.5 m, panel counts, plate-girder depths, towers. R318 river piers and trestle bents are read from the aerial. The three structures are separate (plan gap about 100 m), so there is no seam to match beyond the shared datum. Details and sim checks: `reference/R316-beverly/`, `R317-clover-bar/`, `R318-clover-bar-railway/` `HANDOFF-T2.md`.
- **R302 Quesnell and W337 Fox Drive / Campbell Bridge (Tier 2, 2026-10-15).** `tools/site_r302.py`, `site_w337.py` (helpers `t2lib.py`, LiDAR `profiles.csv` written by `lidar_pil.py`). One datum, 618.30 m, for both (clips give 618.44 river and 618.09 creek). **R302 sourced:** plan from the OSM carriageways (axis midway between them, S to N), 315.7 m; deck level a quadratic through the 2018 first returns (18.3 to 20.7 m above the datum); six spans 50 / 54.9 x 3 / 53.3 + 46.6 m and five piers (PIEVC, IABSE 2008); two steel cap extensions per pier (ten, CISC Alberta 2011 page and the 2015 photographs); deck width -25.4 to +22.0 m, the median barrier, the 4.2 m east path and the Fox Drive merge lane read off the 2019 aerial. **R302 assumed:** the order of the spans (simple span at the south end), shaft spacing and size, 14 girder lines, haunch depths, cap depth, lane widths. **W337 sourced:** plan, 89.1 m, three lanes each way, south sidewalk and north path (OSM), deck level 9.5 to 10.1 m above the datum (LiDAR), overall width -16.0 to +17.5 m (aerial), railing and lamps (2012 photograph). **W337 assumed:** everything under the deck (three 29.7 m spans, two bents of six columns, 12 concrete girders 1.5 m deep) because no source or photograph shows the underside. The two bridges are 430 m apart and do not touch; the Fox Drive ramp between them is a ground road and is not modelled, so the only seam is the shared datum and palette. Details and sim checks: `reference/R302-quesnell/HANDOFF-T2.md`, `reference/W337-fox-drive/HANDOFF-T2.md`.
- **Y86 Bremner Cloverleaf (Tier 2, 2026-10-15).** `tools/site_y86.py` (helpers `t2lib.py`; heights from the committed `elevation/y86-samples.json`, regenerate with `site_y86.sample()`). **Sourced:** plan from OSM (both decks, Highway 21 approaches, both loops, six outer ramps added to `geometry.json`); deck levels from 2018 LiDAR first returns (677.27 m east, 677.70 m west); ramp and approach road surface from the 2018 bare earth (embankments up to 7 m); N-1 and S-6 span lengths, 5 girder lines per span (15 girders = 5 x 3), clear roadways 14.2 m and 16.6 m, columns and piers from the Alberta inspections; girder depth from the 5.3 m posted clearance. **Assumed:** abutment and pier stations along the OSM line, S-6 girder count (6), ramp roadway 8.6 m, 4:1 slopes, approach width 12 m, lamps, grass colour; Highway 16 and signs not modelled. The City 2019 orthophoto is black here (county), so the plan was checked against the LiDAR image, not an aerial. Details and sim checks: `reference/Y86-bremner/HANDOFF-T2.md`.
- **H52 Sherwood Park Cloverleaf (Tier 2, 2026-10-15).** `tools/site_h52.py` (heights from the committed `elevation/h52-samples.json`, regenerate with `site_h52.sample()`). Four decks: E-7 and W-8 (freeway over Henday, welded girders, 6 and 7 lines), EN1-9 (flyover over Henday) and EN2-10 (flyover over the freeway, concrete girders), plus 4:1 approaches, the flyover chain, four loops and the collector ramps. **Sourced:** plan from OSM (extra ramps and both Henday carriageways added to `geometry.json` from the OSM API); levels from 2018 LiDAR (deck first-return fit, road surface bare earth); girder depth from the 5.3 m posted clearance over Henday. **Assumed:** the inventory prints read as deck width 16.1 / 19.8 / 13.9 / 13.9 and spans 65.5+63.0, 65.5+63.0, 63.0+60.5, 36.5+35.0 (not confirmed by an inspection), pier on the Henday median, girder counts, columns, steel colour, ramp widths, lamps. Henday itself is not modelled. The 2019 orthophoto covers only the west half; the plan matches it there. Details and sim checks: `reference/H52-sherwood-park-cloverleaf/HANDOFF-T2.md`.
- **H39 Henday / Yellowhead west (Tier 2, 2026-10-15).** `tools/site_h39.py` (heights from the committed `elevation/h39-samples.json`, regenerate with `site_h39.sample()`). All ten Alberta file 85047 decks: N-1 and S-6 (Henday over Yellowhead), NW-7 and SE-8 (ramps over Yellowhead), WS1-9, WS3-11, EN1-12, EN3-14 (flyover and loop decks), and the three-span flyovers WS2-10 and EN2-13 over Henday. Ten ramp and mainline chains (Henday 600 m each side of the deck, ramps over their full mapped length inside the LiDAR clip) on 4:1 embankments, with slopes cut short where a road at a similar level runs alongside. **Sourced:** plan from OSM (ramps and Yellowhead carriageways added to `geometry.json` from the OSM API); levels from 2018 LiDAR (deck first-return fit, road = bare-earth crown); spans, clear widths, column counts and girder type from the inspections; girder depth from the published clearances. **Assumed:** abutment and pier stations (first pier in the median between the first two roads under, then the spans), girder line counts of the WG decks, column sizes, ramp roadway width 8.6 m, approach widths, lamps. Not modelled: Yellowhead Trail, guardrail, signs, MSE walls. H38 (Henday / Stony Plain Road) is built (see below). Details and sim checks: `reference/H39-henday-yellowhead-west/HANDOFF-T2.md`.
- **H50 Henday / Yellowhead east (Tier 2, 2026-12-14).** `tools/site_h50.py` (road and embankment code from `site_h39.py`; heights from the committed `elevation/h50-samples.json`, regenerate with `site_h50.sample()`). Twelve Alberta decks: files 76652 (N-3, S-4, NW1-5, NW2-6, SE-7, NW3-8, ES-9), 76650 (N-4, S-5, NW-6 over the WS ramp and CPR) and 78972 (N-1, S-2 over the CN Clover Bar yards); N-3 and 78972 S-2 each carry a ramp lane beside the Henday on one deck. Deck edges off the OSM lines come from the LiDAR and the OSM bridge outlines (2026-12-23). Eleven road chains on 4:1 embankments. **Sourced:** plan from OSM (chains, carriageways and rail added from the OSM API); levels from 2018 LiDAR (first returns within 1.5 m of the median, because the flyovers pass over the Henday decks; road = bare-earth crown); spans, span count, girder type, clear roadway and clearances from the Alberta Structure-Export.csv (SE-7's sixth span, 63.6 m, derived from its nominal length); single columns with hammerhead caps under the steel flyovers from the Commons photo. **Assumed:** abutment and pier stations (a search over both span orders that keeps every road and track under the deck and the piers clear of them), girder and column counts, ramp widths, lamps. Deck tops are within 0.4 m of the 2018 DSM. Not modelled: Highway 16, the rail lines, MSE walls, signs. Details and sim checks: `reference/H50-yellowhead-east/HANDOFF-T2.md`.
- **H38 Henday / Stony Plain Road (Tier 2, 2026-12-23).** `tools/site_h38.py`, a configuration for `tools/interchange.py`. The six 2011 decks of Alberta file 81038. N1 and S1 each carry a loop-ramp lane, which OSM maps as a separate bridge. **Sourced:** plan from OSM, levels from 2018 LiDAR (deck tops within 0.15 m of the DSM), spans and widths from the Alberta export, girder counts from the inspections, deck edges, joints, skews and lane lines from the 2019 aerial. **Assumed:** girder depth, N1's girders and columns, the use of the strip outside the west barriers. Details: `reference/H38-henday-stony-plain-road/HANDOFF-T2.md`.
- **H282 Henday / Petroleum Way (Tier 2, 2026-12-23).** `tools/site_h282.py`, a configuration for `tools/interchange.py`. The three 2016 decks of Alberta file 77416, one NU span each; the roads join H50's. **Sourced:** plan from OSM, levels, deck edges and the opening from 2018 LiDAR, spans and widths from the Alberta export. **Assumed:** girder count and depth, lane lines. Details: `reference/H282-petroleum-way/HANDOFF-T2.md`.
- **H281, H51, H49, H48 and H47, the rest of the east Henday (Tier 2, 2026-12-24).** `tools/site_h281.py`, `site_h51.py`, `site_h49.py`, `site_h48.py`, `site_h47e.py` (Victoria Trail and CN) and `site_h47.py` (Manning Drive), configurations for `tools/interchange.py`. 21 Alberta structures. **Sourced:** plan from OSM, levels and deck edges from 2018 LiDAR (deck tops within 0.18 m of the DSM), spans from the Alberta export, joints and lane lines from the 2019 aerial (not H51, where it is blank). **Assumed:** girder count and depth, columns, some span orders. Details: each folder's `HANDOFF-T2.md`.
- **W343 Whitemud / 17 Street (Tier 2, 2026-12-24).** `tools/site_w343.py`. Alberta 85248-1 over 17 Street (two decks) and 85046-1 over CN (four decks side by side, with full-height abutments and wingwalls). **Sourced:** plan from OSM, levels from 2018 LiDAR, spans from the Alberta export, edges, lane lines, barriers and wingwalls from the 2019 aerial. **Assumed:** girder count and depth, clearance over 17 Street, the railway deck's 58 m width (Alberta: 51.1 m), wingwall heights. Details: `reference/W343-whitemud-17-street/HANDOFF-T2.md`.
- **Y87 Highway 16 / Highway 824 (Tier 2, 2026-12-24).** `tools/site_y87.py`. Alberta 76159-1, three spans on leaning legs. **Sourced:** plan from OSM, levels and edges from 2018 LiDAR, spans, girder and leg counts from Alberta. **Derived:** girder depth, from the measured clearance. **Assumed:** the amount of lean, leg size, lane lines. Details: `reference/Y87-yellowhead-highway-824/HANDOFF-T2.md`.
- **D115 Highway 28 / Highway 28A (Tier 2, 2026-12-24).** `tools/site_d115.py`. Alberta 76625-1, one four-span deck skewed 47 degrees, drawn as two halves. **Sourced:** plan from OSM, levels and edges from NRCan's 1 m mosaic, spans, girder and column counts from Alberta. **Derived:** girder depth, from the measured clearance. **Assumed:** span order, column size, lane lines. Details: `reference/D115-highway-28-28a/HANDOFF-T2.md`.
- **Sherwood Park Freeway: S104 to S107, S344, S345 and Z126 (2026-12-24).** Configurations for `tools/interchange.py`. Sources and assumptions are in each folder's `HANDOFF-T2.md`. Two sites do not take their levels straight from the LiDAR: S344 (a train stood on the bridge, so the empty half is used) and Z126 (built after the survey, so the levels are designed).
- **Groat Road: R304, G347, G116, G117, Z125, T133 and G119 (2026-12-25).** Built on `tools/groat.py`, which sweeps a cross-section (lanes, barriers, walks, track slab) along the bridge line, with skew and crossfall. G116 is a flat polygon plate instead. Sources and assumptions are in each folder's `HANDOFF-T2.md` (G347: `R304-groat/HANDOFF-G347.md`). Z125's span, width and girders are placeholders.
- **North Henday H40 to H46, D114, Q102, Q346 and Q103 (Tier 2, 2026-12-24).** Configurations for `tools/interchange.py`, 16 Alberta structures. **Sourced:** plan from OSM, levels and deck edges from 2018 LiDAR (Q103: NRCan's mosaic), spans from the Alberta export, joints and lane lines from the 2019 aerial, or Esri imagery where that is blank (D114, Q102, Q346, Q103). **Assumed:** girder count and depth, columns, most clearances. The paths on H42, H43, H44 and H46 stand 0.4 to 0.5 m above the road in the LiDAR and are modelled so. In `bridgelib.preview`, deck markings can look broken and girders can show through the deck: that is its painter's sorting, not the model. Details: each folder's `HANDOFF-T2.md`.
- **H348 Henday / 170 Street and Q349 Highway 2 / CN at Morinville (Tier 2, 2026-12-25).** `tools/site_h348.py` (Alberta 85087-1) and `tools/site_q349.py` (76054-2 and -3), configurations for `tools/interchange.py`. **Sourced:** plan from OSM, levels from LiDAR (Q349: the 2015 survey), spans from the Alberta export, joints and lane lines from the 2019 aerial (H348) and Esri imagery, including a 2014 Wayback release (Q349). **Assumed:** Q349's northbound bridge was replaced in 2024, after the survey, so its level and width are inferred. Details: each folder's `HANDOFF-T2.md`.
- **H350 Henday / 82 Street (Tier 2, 2026-12-25).** `tools/site_h350.py`, Alberta 85094-1. The module draws the retaining walls and the ground behind them itself, because the shared slopes narrow toward a deck end and would leave a gap there. **Sourced:** plan from OSM, levels and wall tops from 2018 LiDAR, spans from the Alberta export, deck edges, wall ends and lane lines from the 2019 aerial. **Assumed:** wall thickness, girders, columns. Details: `reference/H350-henday-82-street/HANDOFF-T2.md`.
- **B378 Cement Plant (2026-12-26).** `tools/site_b378.py`, the VFR checkpoint VCCMT. Masses and heights from the 2018 LiDAR; the preheater tower, stacks and west silo block follow a 2014 street photo. Details in `reference/B378-cement-plant/HANDOFF-T2.md`.
- **Whitemud Drive, R298, R299, H36, Q96 and R297 (Tier 2, 2026-12-26).** Configurations for `tools/interchange.py`; one site file each. **Sourced:** plan from OSM, levels from 2018 LiDAR, spans from the Alberta export, joints, piers and deck edges checked on the 2019 aerial (not R297 and Q96, which it does not reach). R298's path under the eastbound bridge is drawn by its own module. **Assumed:** each `HANDOFF-T2.md` lists it. **Q96** was first built from NRCan's 30 m model, 1.6 m too low; it was rebuilt on the 2018 LiDAR (NRCAN-Edmonton_2018-1m). The T128 bridge (W341) and two of H36's ramp decks are newer than the LiDAR and take the level of the road beside them.
- **Buildings B263 to B265, B268, B269, B271 and B277 to B280 (2026-12-27).** Built on `tools/lowrise.py`: walls from a plan, flat or gabled roofs, window rows 5 cm or more proud of the wall. Plans from OSM (B269 traced), roof levels from the 2018 LiDAR. Sources and guesses: `reference/BUILDINGS.md`.
- **Houses B266 (2026-12-27, 84 Street added 2026-12-28).** `tools/houses85.py` (85 Street) and `tools/houses84.py` (84 Street, same layout) hold two tables: `DATA` (plan rectangles, ground and roof shape, measured) and `LOOK` (colours, doors, windows, dormers, read from Street View). To change a house, edit its `LOOK` line; to replace one, add it to `NEW`. Sources and guesses: `reference/BUILDINGS.md`.
- **R284, R286 and R288 (2026-12-27; R285 was dropped 2026-12-29, its track is long gone).** No LiDAR there, so they stand on the sim's own ground at the model's origin (`ON_GROUND` in `gen_bridges.py`). Sources and guesses are at the top of `tools/oldparkway.py`, `site_r286.py` and `site_r288.py`.
- **LRT yards B409 to B412 and Z408 (2026-12-27).** What is sourced and assumed is in `reference/LRT-YARDS.md` and at the top of `tools/site_z408.py`. All ballast in a yard is one merged shape on one height function, so nothing overlaps at the switches. Near the main line that height runs over to the main track's rail level.
- **Capital Line South phase 1 (2026-12-27).** Sourced: line (OSM), ground and the 111 Street bridge level (2018 LiDAR), portals, platforms and station form (City booklet 2024). Assumed: rail levels between the fixed points, T134 spans, girders and piers, U407 depth and walls, every roof dimension.
- **Northeast LRT stations and Valley Line West (2026-12-27).** Stations: `reference/LRT-STATIONS.md`. Valley Line West: track lines, crossings and eight of the 14 stops from OSM, ground from the 2018 LiDAR; the other six stop positions, all canopies and the pole spacing are assumed.
- **Deck edges of H39, H52, H53, H54, R319 and Y82 to Y86 (2026-12-27).** Sourced: edges from the 2018 LiDAR. Assumed: columns moved with the deck; the R319 southbound columns stand west of the path.
- **LRT track, stops and portals (2026-12-27).** Sourced: track lines, crossings and platform positions (OSM), ground (2018 LiDAR), trench walls (2019 aerial), the look of the portals (Street View). Assumed: canopies, pole spacing, wire heights, the U397 heights, the U398 depth. Every model carries its own three LODs, the last under 1,000 vertices. Details: `tools/lrtlib.py` and `reference/LRT-PORTALS.md`.
- **Night of 2026-12-26 and 27: 67 more sites (Tier 2).** South and east Henday, QE2, the river footbridges, the Yellowhead west of the city, Highways 15, 21, 28A, 37, 643 and 825, the CN and LRT bridges in north Edmonton, St. Albert's footbridges, and the far river highway bridges. Configurations for `tools/interchange.py`, `footbridge.py` or `riverfoot.py`; each `HANDOFF-T2.md` lists what is sourced and what is assumed. **Least certain:** M352 (two added spans, 14.2 m each, by subtraction), Z371 (second span from a photo), D357 and Z361 southbound (2022, newer than the LiDAR), Z363 (mast shape and colour), Z365 (deck level, under trees), R314 (deck level, about 0.3 m), H55. R331's five through trusses are measured from the 2021 LiDAR; panel count and colour are assumed. River piers are drawn as solid shafts without a source. **Y58:** about 14 m2 of line paint sits 5 to 8 mm above the deck instead of 20 mm.
- **Builder options added:** `interchange.py`: `NEAR_FIT` (straight approach grade near a deck end, so vehicles in the LiDAR make no humps), `RAIL_SW` (railing colour), and deck keys `level` (deck height set by hand at the two ends, or start, middle and end for a vertical curve), `through` (side girders above a railway deck), `cut` (ground lowered after the LiDAR flight). The automatic deck fit drops points more than 1.5 m from the middle level, so a long deck that climbs needs `level` (R330). `footbridge.py`: `SHIFT`, a callable `DEPTH`, `HOOPS`, `MAST`. `riverfoot.py`: the large river footbridges.
- **Whitemud Drive footbridges W379 to W382, W384 and W387 (2026-12-26).** `tools/footbridge.py`: a narrow deck with hoop screens on concrete girders, half-through trusses, box trusses or a haunched deck truss. The LiDAR sees the top of the screens, so the deck level is that less 2.3 to 3.1 m. W379 and W380 have no street photo; their form is inferred from Alberta's span type.
- **Y82 Yellowhead / 17 Street (Tier 2, 2026-12-14).** `tools/site_y82.py`, a configuration for `tools/interchange.py`. Both 17 Street decks, B142 and B133 (Alberta 76654-1, 76653-1), and the three CN rail bridges (76655-1, 82181-1, 73798-1), with 17 Street and the Camrose and Brettville lines on fill. Both decks are closed (2026-10-22) and are being replaced (B142 is being demolished, B133 comes down in 2027); they stay in the model for now at William's request. **Sourced:** plan from OSM, levels from 2018 LiDAR (deck tops within 0.15 m of the DSM), spans and clearances from the Alberta export. **Assumed:** pier stations (the 1950s CN bridges with 0.5 m shoulders), girder depths, ballasted rail decks (Alberta gives timber), columns. Details: `reference/Y82-yellowhead-17-street/HANDOFF-T2.md`.
- **Y83 Yellowhead at Broadmoor (Tier 2, 2026-12-14).** `tools/site_y83.py`, a configuration for `tools/interchange.py`. Seven 2016 Alberta structures drawn as nine decks: Highway 16 E and W (76339-4, -5) and SE (76339-3, two OSM lines) over the WS ramp and the CPKC tracks, ER1, ER2 and WR (76649-3, -4, -2), and Broadmoor Boulevard over Highway 16 (76648-7, two carriageways). Ten road chains on 4:1 embankments that join H50 at lon -113.3365. **Sourced:** plan from OSM, levels from 2018 LiDAR (deck tops within 0.2 m of the DSM), spans and clearances from the Alberta export. **Assumed:** pier stations, the split of the shared decks, girder and column counts, ramp widths. Details: `reference/Y83-yellowhead-broadmoor/HANDOFF-T2.md`.
- **Y84 Highway 16 / Sherwood Drive (Tier 2, 2026-12-14).** `tools/site_y84.py`. Alberta 76647-1 (2016, two 40.85 m NU spans) drawn as three decks on one median pier: southbound, northbound and the Trans Canada Trail. **Sourced:** plan from OSM, levels from 2018 LiDAR (deck tops within 0.2 m of the DSM), spans and clearance from the Alberta export. **Assumed:** a 3.5 m shift of the structure to match the LiDAR deck ends, the width split, columns. A truck on the northbound deck in the 2018 LiDAR led to two fit rules in `interchange.py` (`DECK_REF_PCT`, a straight-line fallback), which leave the other sites unchanged. Details: `reference/Y84-yellowhead-sherwood-drive/HANDOFF-T2.md`.
- **Y85 Yellowhead / Clover Bar Road (Tier 2, 2026-12-14).** `tools/site_y85.py`. Alberta 76646-1 and -2 (1968): Highway 16 over Clover Bar Road on three box-girder spans (10.7, 16.8, 10.7 m), each structure drawn as the through-lane deck and its off-ramp lane. **Sourced:** plan from OSM, levels from 2018 LiDAR (deck tops within 0.13 m of the DSM), spans, widths and clearance from the Alberta export and the 2012 inspection forms. **Assumed:** abutment stations measured on the LiDAR (`a0`, because the pier search pushed the short decks off their mapped lines), girder depth, columns, the width split. The piers come within 0.5 to 2.7 m of the assumed road and path widths. Details: `reference/Y85-yellowhead-clover-bar-road/HANDOFF-T2.md`.

## Left for William, and what is still missing

- In the sim: whether the terrain clips piers and abutments; the datum offset (compare a model's datum with the sim's ground at the site); the High Level ridge. LODs for far views: yes, see "Standard practice: LODs and draw distance" below (B262 popped in at about 0.5 nm on one LOD).
- No night lighting, no transparency, no textures on any of these. Glass is opaque. Lamps are plain poles.
- The two unbuilt-in-data structures (R310 verticals, the Muttart ramp grade) and every "assumed" item above are marked for replacement when drawings or photos with a scale turn up (`BLOCKERS.md` section 5).
- N258 to N260 and G116 and the other ravine decks that share a road with these are not part of Tier 1.

## Exclusion polygons, palette size, Muttart greenhouses (2026-10-15)
- `tools/exclusions.py` writes one or more exclusion polygons per site into `edmonton-bridges.xml` (block between `BEGIN/END exclusions`): the plan-view union of the model's triangles, grown 4 m, simplified, cut open at loop holes. Same attributes as the CYXD polygons (buildings, OSM/MS buildings, TIN; `ExclusionFlags` 3). Not confirmed in the sim. Library objects (sim-placed trees and the like) are not excluded; that needs an `ExclusionRectangle`.
- The palette strip is padded to 64 swatches (1024 x 16) so it is a power of two like CYXD's; it was 864 wide, the suspected cause of pink models. Real swatch indices did not change.
- B254 support greenhouses were turned 90 degrees: ten rectangles read off the 2019 orthophoto (long bays, ridge along the ring's NW-SE axis). The four pyramids already matched the aerial.
- Thumbnail cropped to 412 x 170 (the package validator rejected 412 x 250).

## Standard practice: snow (2026-12-29)

- Decks, platforms, tracks and roads stay clear of snow: `gen_bridges.py` puts `<NoSnow/>` in their `<SceneryObject>` (before `<LibraryObject>`, the order in `bglcomp.xsd`). There is no such switch for a material or a polygon; it works on a whole placed object.
- So `bridgelib.save_chunks` writes a model with grass slopes or roofs as two: `<name>` (no snow) and `<name>_snow` (the grass slopes, and roof faces of 4 m2 or more, which turn white with the ground around them). `split_snow` decides. Buildings (`BUILDINGS`) are not split and take snow everywhere.
- To see it: `python fl.py load <full path>\edmonton_snow 30` (in `tools/in-sim-review/`) loads the review flight with 0.3 m of snow; run `hold_camera.py` with `DAY=15` for January light.

## Standard practice: fitting a bridge to the sim's ground (2026-12-29)

The sim's ground is not the LiDAR's: it can lie up to 7 m lower on a railway causeway, or a little higher on a road, and the road painted on it is not always where OpenStreetMap has it. So look at each bridge in the sim, then set these options in its site file (`site_<code>.py`, read by `interchange.py`):

| Option | Effect |
| --- | --- |
| `APP_LIFT = 0.3` | approaches this much higher (m), where patches of the sim's ground show through them |
| `APP_UNDER = 1.2` | the far ends of the approaches go this deep under the ground (usually 0.6 m), where an end stands open |
| `SIM_LOW = (3.2, 1.5)` | the sim's ground lies this far under the LiDAR's before and after the bridge: the approach becomes an embankment on that ground, with a longer way down |
| `APP_WHOLE = True` | approaches drawn all the way down, where the sim's ground has none of the fill |
| `DECK_LIFT = 0.3` | decks higher (lower if negative) |

- **`SIM_LOW` is measured, not guessed.** `nplan.py` lists points beyond each approach end and `nground.py` reads the sim's ground there (both in `tools/in-sim-review/`). Read beyond the model, never on it: a model is solid, so a reading on an approach gives back our own road.
- **Plain bridges** (`plainbridge.py`) take `lift` and `under` for each deck in their table instead.
- **Grass strips:** `NO_GRASS` in `terrain.py` lists river bridges whose banks get no grass polygon, because it showed as a yellow-green strip.
- **Boulders:** `ExcludeRocks` alone leaves the sim's boulders on the decks; `exclusions.py` sets the other flags that clear them.
- **Colors look brighter in the sim than in the palette.** In June noon light a swatch around 118 already reads as light grey, and one above 180 as pure white. Roofs take `CONCD` or darker, slopes a dull olive.
- **Load order:** the Calgary package has `PackageOrderHint` `CUSTOM_AIRPORT_PATCH`, so it loads after add-on airports. With `CUSTOM_WORLD_SCENERY`, the exclusions of an add-on Calgary airport removed the five bridges beside it.

## Standard practice: the bridge is the high point, cars, causeways, creeks (2026-12-29)

- **High point.** `approach.crest` and `interchange.lift_decks` raise a deck's ends (at most 1.5 m) until its approaches need not climb above it. Lane lines run on down the approaches.
- **A hump or a bend that is still there** means the sim's ground is lower, or its road lies elsewhere, than the LiDAR and OSM say. Measure the ground along the road, then set `SIM_LOW` and, for the bend, `off` in the chain (Z506: OSM's road bends 5 m north, the sim's runs straight).
- **Cars** drive on our decks when the exclusion polygon keeps the sim's roads (`ExclusionFlags` 6, not 7). `exclusions.NO_TRAFFIC` lists the bridges without them: the High Level (they used the streetcar deck). The old Walterdale's strip is off too.
- **`CAUSEWAY = (level of the sim's ground, metres before, metres after)`** in a site file makes the approach a bank up to the road's level (Z461, Z462 at Wabamun).
- **`sim-track.json`** (in `tools/`) holds the sim's ground every 30 m along a railway, measured in the sim. Where that lies below the real track past an approach, on a side with a `SIM_LOW` drop, the bank runs on level until the two are within `MEET` (0.9 m). The Camrose trestles (Z434 to Z439) and Z476 at Gibbons need it: the sim's track sags up to 4 m for 100 to 200 m beyond their banks. Every railway with a `SIM_LOW` has been measured.
- **Water polygons of ours draw nothing in the sim.** Tried: river and pond types, strips and squares of 10 and 30 m, on the ground as it is and on levelled ground, `Layer` 1. `plainbridge.CREEK` puts a dark, glossy surface under the deck instead (Z518 only so far).

## Standard practice: LODs and draw distance (2026-11-25)

Found on B262, which popped in about 0.5 nm out while the sim's own downtown towers stay in view for 5 nm and more. Apply this to every new model (bridge, station or building), and to an older one when it is next touched.

**Why a model pops in.** MSFS 2024 does not pick LODs by distance. It uses the share of the screen height that the model's bounding sphere covers (SDK: Models and Textures > Modeling > LODs > "LOD Selection System"; offline copy in `C:\MSFS 2024 SDK\Documentation\public\flighting\models-and-textures\modeling\lods\lod-selection-system\index.md`). Each LOD also has a floor set by its vertex count. The effective `minSize` is the larger of the XML value and that floor, so a dense LOD is held back until it is big on screen, whatever the XML says. A model with only one dense LOD is not drawn at all below that floor. Below 0.1 % of the screen nothing is drawn.

| Vertices in the LOD | Ultra | High | Medium | Low |
| --- | --- | --- | --- | --- |
| 1,000 | 0 % | 0 % | 0 % | 0 % |
| 2,500 | 0.7 % | 1.0 % | 1.4 % | 2.0 % |
| 5,000 | 1.4 % | 2.0 % | 2.8 % | 4.0 % |
| 30,000 | 8.5 % | 12 % | 17 % | 24 % |
| 60,000 | 17 % | 24 % | 34 % | 48 % |

**Rule of thumb.** Screen share ≈ sphere diameter / (1.15 × distance) for a 60° vertical field of view. B262's sphere is about 105 m across, so at 5 nm (9.3 km) it covers about 1 % of the screen. Its full model has 11,000 vertices, which needs about 4 % (about 1 nm), and it popped in at about 0.5 nm on the user's settings.

**What to do.**
- Every model gets LODs **automatically** (2026-11-25). Unless a site supplies its own, `bridgelib.save_chunks` gives each chunk lower LODs built from its own largest polygons. Down-facing faces go first, then the rest smallest first, down to vertex budgets of 10,000, 2,500 and 950 (`LOD_BUDGETS`). A budget is used only when it is under 60 % of the chunk's count. Each LOD's `minSize` is written as the SDK's vertex floor on High (`VERTEX_FLOOR`, `min_size_for`), and the last LOD gets 0. Chunks under 1,000 vertices get none: they have no floor already. This works on big chunked models too (each chunk is its own model with its own LODs). Nothing to do for a new site; check the counts in the XML after a run.
- The last LOD (under 1,000 vertices) has no vertex floor, so the model stays drawn until it falls under 0.1 % of the screen.
- What the automatic LODs keep. The 10,000 and 2,500 LODs kept the High Level's trusses and trestle towers, and Walterdale's arches and hangers. The 950 LOD keeps decks, piers and abutments, but drops thin members built from many small pieces (the High Level trusses, Walterdale's arch ribs). That LOD only shows where the structure is a few pixels (past about 11 nm for Walterdale, 35 nm for the High Level), so it is acceptable. For a landmark whose far silhouette matters, build the LODs by hand instead.
- Hand-built LODs (as B262): a site's part is `(model name, BMesh, [(minSize, BMesh), ...], LOD 0 minSize)`. Build every LOD from one function with an `lod` argument (see `site_b262.model`) so they stay in step. The last should be the silhouette in about 40 boxes (24 vertices each): masses, towers, arches and trusses as solid shapes, deck slabs; no rails, window bands, balconies, lamps or trim. A middle LOD drops the many small parts (rails, mullions, balcony glass) and keeps their slabs. Write `minSize` falling to 0 on the last; B262 uses 4 / 2 / 0 for 11,072 / 6,104 / 696 vertices. Hand-built LODs need a one-chunk model (under 60,000 vertices).
- LOD files are `<name>_lod1.gltf` and up, beside the main file, listed in its ModelInfo XML. Each run deletes the old ones first.
- Library objects (stock trees) are Asobo's models and have their own LODs.

**Stock tree sizes.** Stock MSFS 2024 trees are placed at scale 1 at their own size. That is 18 to 42 m for the birch, poplar and pine GUIDs in use, and 62.5 m for the cypress. At scale 1 they stood 2 to 5 times too tall at B276. The size is a float after tag `0x21` in each GUID's record in `fs24-asobo-modellib-vegetation`'s `bglindex.bout`. That file is stored uncompressed inside `StreamedPackages\fs24-asobo-modellib-vegetation\content\minimal.fsarchive`. Take that size as the tree's height and scale each placed tree to its LiDAR crown height (`SIZE` in `site_b276.py`). Objects take an optional sixth field, the scale (`gen_bridges.py`). The CYXD Hangar 19 trees (`airport-cyxd/tools/hangars.py`, birch and poplar GUIDs at scale 1) look fine in the sim (2026-11-25). Scale a tree only when it is clearly too tall in the sim or against its crown height, as the B276 cypress and pines were.

**Coplanar faces.** Never put two faces in the same plane where they overlap: the sim z-fights them (B262's parapet caps were solid boxes whose tops lay in the roof plane). Raise a parapet above the roof, end a stripe below it, and set an added face a few cm proud of the wall it sits on. On an `interchange.py` site with ramps or tracks close below an embankment, set `KEEP_CLEAR = True` so the grass slopes stop at them.
