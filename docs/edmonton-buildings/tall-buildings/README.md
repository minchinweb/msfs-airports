# Tall buildings around Edmonton, for VFR landmarks

Made 2026-12-27. Every building of 15 m or more (about 5 storeys) that the sources show, ranked by how useful it is likely to be as a landmark.

- `tall-buildings.csv`: the ranked buildings. `tall-structures.csv`: masts, stacks, silos and other things that are not buildings, by height.
- `tall-buildings-map.png`: all of them, with the top 60 numbered.

## Columns

- `height_m`: highest part of the roof above the ground (98th percentile, so a thin spire or antenna is left out). `height_source` says where it came from.
- `stands_out_m`: height less the average of the five tallest others within 500 m (9 m, about the tree canopy, fills any gaps). Negative means taller neighbours.
- `landmark_score`: the average of `height_m` and `stands_out_m`. The list is sorted by it.
- `nearest_as_tall_km`: distance to the nearest building at least as tall. Blank for the tallest.
- `note`: read this before modelling from a row.

## Sources

- City of Edmonton Rooflines (2019), `data.edmonton.ca` dataset `jpxi-a9a5`: outlines and heights, inside the city only.
- NRCan HRDEM LiDAR, 1 m, May 2018: DSM minus DTM inside each outline. Used for the height wherever it agrees that a building is there. It also separates towers that share one City outline.
- OpenStreetMap (ODbL): names, addresses, towers newer than the LiDAR, buildings outside the city, masts and stacks.

## Limits

- Buildings newer than 2019 appear only if OSM has a height or at least 4 floors for them. A height from floors is 3.1 m each plus 2 m.
- Outside the city, only OSM buildings with a name, a type (apartments, office and so on), a height or floors were checked. That list is not complete.
- "No OSM building here; may be demolished" means just that. It was not checked.
- LiDAR can miss a thin guyed mast. `tall-structures.csv` gives the OSM height too.
- `sweep.py` checked all 70,031 City roofs of 200 m2 or more listed under 12 m. Four were really taller, one of them a 97 m tower listed as 5.3 m. Smaller roofs were not swept.

## Refresh

In a venv with `rasterio pyproj numpy scipy shapely matplotlib`, with DATA_DIR any folder outside the repo:

1. Roofs: `https://data.edmonton.ca/resource/jpxi-a9a5.json` with `$query=select layer,building_height,elevation_ground,elevation_rooftop,area,the_geom where building_height>=12 limit 10000`, saved as `roofs.json`. It needs a browser-like user agent.
2. POST `osm-query.txt` and `osm-places-query.txt` to `https://overpass-api.de/api/interpreter` (field `data`), saved as `osm.json` and `places.json`. Check that each starts with `{`; a busy server returns text. Start `osm-near.json` as `{"elements": []}`.
3. `python -I sweep.py DATA_DIR` (2 minutes), `python -I measure.py DATA_DIR` (4 minutes), `python -I build.py DATA_DIR`.
4. `python -I fetch-near.py tall-buildings.csv DATA_DIR/osm-near.json`, then `measure.py` and `build.py` again. This matches the plain, untagged OSM buildings.
