# Bridges: aerials, elevation and night references

Written 2026-10-14. What was collected for the 21 reference folders in `reference/`, where it came from, how to refresh it, and what is still missing. Companion files: `RIVER-LEVEL.md` (gauge and water height) and `ELEVATION.md` (per-bridge deck and river heights).

## Per-folder layout

Each `reference/<site>/` now has:

- `aerial/ortho-2019.jpg` and `.json`: City of Edmonton 2019 orthophoto, north up, EPSG:3776 (NAD83(CSRS) / 3TM 114). The `.json` has the bounds and pixel size so a pixel can be placed: `x = xmin + (col+0.5)*pixel_m`, `y = ymax - (row+0.5)*pixel_m`. Pixel size is 0.2 m (up to 0.7 m for T133, whose outline spans 5 km).
- `elevation/dtm-2018-1m.tif`, `dsm-2018-1m.tif`, `README.md`: 2018 LiDAR clips and the per-deck numbers. EPSG:3979 (Canada Atlas Lambert), 1 m, metres CGVD2013.
- `night/*.jpg` and `SOURCES.md` (only 7 sites, see below).

Clip extent is the OSM geometry in `geometry.json` plus 120 m, at least 500 m across. `P152-muttart/B254-conservatory/` has its own copy.

## Aerial photos

- Source: `https://gis.edmonton.ca/site1/rest/services/Imagery_Public/2019_RGB_Pictometry/ImageServer` (`exportImage`, public, no key). The same folder holds `2018_RGB_Pictometry` (same 7.5 cm native pixel, matches the LiDAR year) and `2020_Spring_RGB_Pictometry_Tiled` (map tiles, bare-tree spring view, useful for outlines under summer leaf). Native pixel is 7.5 cm; the clips here are 0.2 m. Rerun at 0.075 by editing `RES` in the script.
- The images are true-vertical (the High Level sample shows no lean) and sharp enough to count truss panels, piers and lane markings. For modelling use them as a plan reference: bridge outline, pier positions, approach geometry, building footprints.
- Method: the CYXD project used Esri Wayback tiles (`docs/cyxd/hangar-footprints.md`). These City images are far finer than Esri's 0.18 to 0.7 m and are dated, so they replace Wayback here.
- Gotcha: the City site sits behind Cloudflare, which refuses Python's default user agent with HTTP 403 and "error code: 1010". The script sends a plain curl-style user agent. Nothing else was needed.
- **Licence not confirmed.** The City service page states none for the Pictometry layers (the LiDAR layers say Open Government Licence - Canada). Treat the images as measuring reference only and do not redistribute them, the same rule `hangar-footprints.md` set for the Esri tiles. If the repo is ever published, check or drop `aerial/` first.
- Refresh: `python fetch-site-data.py [site ...]` in an environment with `rasterio pyproj numpy pillow`. Sites are named by folder substring (`R306`, `T133`). It rewrites the aerial and the DEM clips.

## LiDAR and elevation

- Source: NRCan CanElevation HRDEM, STAC `https://datacube.services.geo.ca/stac/api`, collection `hrdem-lidar`, item `AB-Edmonton-1m` (cloud-optimised GeoTIFFs at `canelevation-dem.s3.ca-central-1.amazonaws.com/hrdem-lidar/AB-Edmonton-1m-dtm.tif` and `-dsm.tif`; the NRCan copy `NRCAN-Edmonton_2018-1m` is the same flight. Each is nodata where only the other has data: AB covers the city, and NRCAN covers the east and south outside the limit. They agree to 0.005 m where both are valid, so `fetch-site-data.py` clips AB filled from NRCAN). 1 m, CGVD2013, nominal date 2018-05-12. Open Government Licence - Canada. The City also serves it as `Imagery_Public/2018_DTM_Lidar_1m` and `2018_DSM_Lidar_1m`.
- A newer 1 m mosaic tile `3_4-mosaic-1m` (2024-10-19) also covers the city. It was not used because the 2018 flight is a single consistent project with known gauge stage.
- The full files are about 9 GB each. The scripts read only the needed windows over HTTP range requests; nothing large is stored.
- Results, with checks: `ELEVATION.md`. The High Level upper deck reads 47.54 m above the river against the handoff's 47.55 m, which supports both the LiDAR and the handoff's datum.
- Limits: the DSM sees only the first return, so a deck under another deck (High Level lower road, Menzies walkways under the rail deck, Tawatinâ lower path) reads as the upper one. A sparse return over a river is smooth and can scatter by 0.1 m. Catenary, vehicles and railings add up to a metre on the DSM; the spread is in `data/elevation-summary.json`.
- `analyze-elevation.py` regenerates `ELEVATION.md`, the per-site `elevation/README.md` files and `data/elevation-summary.json`.

## Night lighting

`night/` exists for seven sites. All images are from Wikimedia Commons under CC licences, 1800 px copies, with author, date, licence and page link in each `SOURCES.md`, plus a paragraph on what the lighting looks like. Run `python fetch-night-photos.py` (standard library only) to refetch.

| Site | Night photos | Gist |
| --- | --- | --- |
| R306 High Level | 8 | Cool blue-white LED line along the upper chord, piers floodlit in the same colour (colour changes by event). |
| R305 Menzies | 3 | White LED edge line along the LRT deck, same pier floods. |
| R307 Walterdale | 2 | White arch edges, warm street lamps. |
| R309 Low Level | 3 | 2006: warm amber outline along the old truss, orange street lamps. Old photos. |
| F256 Funicular | 4 | White vertical LED bars in the railings, warm under-bench light. |
| P152 Muttart | 1 | Blue/violet pyramid ridge lines. |
| B255 Hotel Macdonald | 1 | Warm floodlit facade. |

**Not found: night photos for R308 James MacDonald, R310 Tawatinâ, R311 Dawson, R304 Groat, G116, G117, G119, T133, Z125, N258, N259, N260, V257.** Searches of Commons and the web gave daytime or dusk images only (a Dawson dusk frame shows no deck lighting). Leads that are not freely licensed: LocationScout's Tawatinâ page (copyrighted), Tom Arban's Walterdale press-kit photos (the City's `v2com-newswire` release), the City's "Light the bridge" page photo. For the plain road bridges the lighting is presumably ordinary roadway lamps on posts, but no photo here confirms the lamp colour (the High Level and Low Level frames show orange sodium street lamps on the approaches, so older lamps are orange and any newer LED retrofit is not documented).
- Dawson (a truss) is the likeliest to have photos on Flickr or from the City's Edmonton Archives; neither was searched in depth.
- Colour temperatures in the table above are read by eye from long-exposure photos, which shift colour. Verify against a source with stated colour (the City's lighting specification for the High Level is described by Lumenpulse and in Construction Canada's article "Historic bridge gets a bright new look").

## Street-level photos

`street/` exists for 20 of the 21 folders (none for Z125 Wellington, which has no Mapillary frame within 250 m). Up to 5 daytime frames each, 2048 px, from Mapillary (licence CC BY-SA 4.0, credit the creator, listed in each `street/SOURCES.md`). About 24 MB in all, committed. Most frames are 2018 dashcam sequences (user `lvl5`), so lamp posts, barriers, lane layout and railings are good evidence but paint and signage may be dated. R311 has a single frame, taken in 2024.

- Run: `fetch-street-photos.py [site ...]` with `mapbox-vector-tile` installed (the scratchpad venv has it). The token comes from env `MAPILLARY_TOKEN`, or the first line of the file named by `MAPILLARY_TOKEN_FILE`. **Never commit the token.** A free "Access Token" from a Mapillary developer app with Read on works; the "Client Token" did not for image details.
- Gotcha: the Graph API `images?bbox=` search returns an empty list for this app (even over Paris), so candidates are read from the z14 vector tiles (`tiles.mapillary.com/maps/vtp/mly1_public/2/{z}/{x}/{y}`) and each pick is fetched by id (`graph.mapillary.com/<id>?fields=thumb_2048_url,...`).
- Street photos are taken from the road: they do not show the underside, truss or girder depth, and they are not night frames.

## Measurements and readings

- `MEASUREMENTS.md` (generated by `measure-sites.py` then `write-measurements.py`): along each mapped way, the raised structure run and its rise above the ground under it, deck-top width at deck level, ground profiles every 25 m (`reference/<site>/elevation/profiles.csv`), and roof heights for closed ways. It uses the DEM clips, so regenerate those first. These are DSM-minus-DTM figures, not clear heights, and widths are plus or minus 1 m.
- `STREET-READINGS.md`: what the Mapillary frames show for ten road bridges.
- `reference/<site>/OPEN-QUESTIONS.md`: the other session's review (commit c5f3a92) re-checked against all of the above, with its "Do not invent" list for the site.
- Caveat: the 2018 LiDAR and 2019 aerial predate the Tawatina bridge and the Muttart stop; the 2024 1 m mosaic (`hrdem-mosaic-1m`, tile `3_4-mosaic-1m`) returns the same values there, so it adds nothing for them. `fetch-site-data.py` falls back to that mosaic where the 2018 flight has no data (D115 at Gibbons); the clips keep their `-2018-` names.

## Not done

- No 2018 or 2020 aerials were saved, only 2019. The 2018 service matches the LiDAR year; fetch it with the same script if the date matters.
- Heights are in each `MODEL-HANDOFF.md` (an Update block at the top, refreshed with `update-handoffs.py`). What still blocks is in `BLOCKERS.md`.
- Not committed: about 270 MB of images and rasters were added (aerials about 100 MB, DEM clips about 150 MB, night photos about 13 MB). The aerial and DEM files are gitignored and regenerate with `fetch-site-data.py`.

## Two readings of the LiDAR, 1.25 m apart (found 2026-12-27)

`tools/lidar_pil.py` (`lcc`) treats OSM's latitude and longitude as NAD83(CSRS). pyproj's `4326 -> 3979` applies a datum shift, so it reads the same LiDAR 0.98 m east and 0.78 m south of `lcc`. Use one of them throughout a site.

- **Which fits OSM better:** the pyproj reading. Over 48 road decks (12 outliers dropped), the LiDAR deck centres sit 0.42 m west and 0.02 m south of the OSM lines (standard error 0.2 m, scatter 1.05 m). With `lcc` that would be about 1.0 m. Matching the LiDAR to the 2019 aerial was inconclusive.
- **What uses which:** the 2026-12-26 and 27 deck edges were mostly measured with pyproj. The builder reads levels with `lcc`; on a flat deck that hardly matters.
- **Known leftovers:** the railway decks M352, Q353, D354 and Z377 had their edges set from `lcc` profiles, 0.8 to 1.4 m to one side of the pyproj ones. On Z377 the 2019 aerial puts the edges about 0.4 m from either. Not changed.

## Elevation outside the city (checked 2026-12-27)

- `fetch-site-data.py` fills gaps from NRCAN-Edmonton_2018-1m, then the 1 m mosaic tiles `3_4` and `4_4`. The second tile holds Frog Lake 2024 and Lloydminster 2021 (R330, R331, R332).
- **No federal 1 m LiDAR:** R287, R289, R294, R295, R296, R325, R326, R327, R328.
- **The 30 m model (`mrdem-30`) will not do for a deck level.** Against the LiDAR at eight bridges it reads mostly 1 to 5 m low within 30 m of the ends, 7.5 m at worst.
- **ABMI's bare-earth LiDAR does not cover any of these** (checked 2026-12-27; William had accepted its terms). It is one 7.7 GB archive, `https://ftp-public.abmi.ca/GISData/Lidar/ABMI_lidar_Bare_Earth_DEM.7z`. Its file list, read with range requests, has 12,004 tiles named by easting and northing, all between about 55.4 and 55.9 N (the Christina Lake area). The nearest of the nine bridges is over 160 km away. Nothing was downloaded beyond the file list and the metadata.
- **OSM's map API** returns only ways with a node inside the box. A long straight track can be missed, so use a wide box (M351).
