# Finding and fitting plain bridges

The scripts that make `scenery-edmonton-bridges/tools/plain_bridges.json`. This copy is set up for the Calgary ring road (2026-12-28): the area, the highway number and the "leave out" lists are constants in the scripts. Copy the folder to a scratch `w/` with `osm/` and `ab/` beside it, and put Alberta's `Structure-Export.csv` in `ab/`. Needs numpy, shapely, rasterio, pyproj.

Settings are small JSON files in `w/`: `first.json` (first free number, 780 here), `region.json` (the region name in the table, "calgary-ring") and `main.json` (the main file in `osm/`, "ring.json"). Corrections to single decks are `FIX` and `DROPW` in `merge.py`.

Run in this order, from `w/`:

1. `fetch.py`: the highway and every bridge near it, from OpenStreetMap. `join.py RAW OUT`: joins decks that OSM splits.
2. `cand.py`, `match.py`: Alberta's structures, matched to the OSM bridges and to what is already placed.
3. `group.py`: picks what to build and groups decks closer than 45 m into sites (`sites.json`).
4. `cov.py 3_3`, `meas.py 0 40` and so on: LiDAR clips. `ctx.py`: roads, rails and water around each site.
5. `fitb.py 0 40` and so on: deck line, length, width, levels, spans and skew for each deck.
6. `merge.py`: resolves shared decks and overlaps, moves piers out of traffic, numbers the sites. `clash.py`: lists decks and approaches that still run into another deck.
7. `table.py`: replaces this region's rows in `plain_bridges.json` and leaves the others alone.
8. `pv.py 0 30` and so on: preview pictures. Then `gen_bridges.py z780 z781 ...` (about 80 s for 118 sites).
