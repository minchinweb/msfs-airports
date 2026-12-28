# Finding and fitting plain bridges

The scripts that make `scenery-edmonton-bridges/tools/plain_bridges.json`. This copy is set up for the Calgary ring road (2026-12-28): the area, the highway number and the "leave out" lists are constants in the scripts. Copy the folder to a scratch `w/` with `osm/` and `ab/` beside it, and put Alberta's `Structure-Export.csv` in `ab/`. Needs numpy, shapely, rasterio, pyproj.

Run in this order, from `w/`:

1. `fetch.py`: the highway and every bridge near it, from OpenStreetMap.
2. `cand.py`, `match.py`: Alberta's structures, matched to the OSM bridges and to what is already placed.
3. `group.py`: picks what to build and groups decks closer than 45 m into sites (`sites.json`).
4. `cov.py 3_3`, `meas.py 0 40` and so on: LiDAR clips. `ctx.py`: roads, rails and water around each site.
5. `fitb.py 0 40` and so on: deck line, length, width, levels, spans and skew for each deck.
6. `merge.py`, `table.py`: resolve overlaps, number the sites, write the table. **Not yet adapted to add to the table: as they are, they replace it.**
7. `pv.py`: preview pictures.
