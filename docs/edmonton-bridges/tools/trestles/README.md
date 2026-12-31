# How the long trestles were measured

Run in this order, all in one folder, with a Python that has `rasterio` and `pyproj`. Each reads the files the earlier ones wrote.

1. `tq.py`: the tracks and bridges from OpenStreetMap (`tq.json`)
2. `tprof.py`: LiDAR heights along each bridge, and which have LiDAR
3. `tlat.py`, `tgb.py`: how far the real deck lies beside the OSM line
4. `taer.py`: aerial strips with a metre scale, for reading the towers
5. `ttrace.py`: the line of the track, 160 m past each end
6. `mplan4.py`, then `../in-sim-review/nground.py mplan4.json mout4.json`: the sim's own ground, with the sim running
7. `tdata.py`: the span table; writes `scenery-alberta-vfr/tools/bridges/trestles.json`
