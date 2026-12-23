# Reference subagent prompt

Send this to one general-purpose subagent (the `general-purpose` agent type) at a time. Fill the braces. Do not start the next PRIORITY box until that subagent has returned. Within a box, finish one code (one folder) before the next. Do not commit.

Voice and schema to match: `docs/edmonton-bridges/reference/R311-dawson/NOTES.md` and `docs/edmonton-bridges/reference/R307-walterdale/geometry.json`. How to fetch LiDAR, aerials and street photos is in `docs/edmonton-bridges/DATA-SOURCES.md`.

---

Gather modeling reference for {NAME} ({CODE}) in Edmonton. Repo: D:\Code\msfs-airports.

{ONE SENTENCE: what it is, the project centre, and the road or object it carries.}

{WHAT IT IS NOT. Name the neighbouring codes and centres. Do not copy their span lengths, widths, or pier notes into this folder. Present-day package only. Do not model a demolished span. An under-construction bridge is the finished structure; do not invent a half-built stage.}

Write only:

- docs/edmonton-bridges/reference/{FOLDER}/NOTES.md
- docs/edmonton-bridges/reference/{FOLDER}/SOURCES.md
- docs/edmonton-bridges/reference/{FOLDER}/geometry.json
- docs/edmonton-bridges/reference/{FOLDER}/photos/
- docs/edmonton-bridges/reference/{FOLDER}/street/
- docs/edmonton-bridges/reference/{FOLDER}/aerial/ and elevation/ (from the fetch script below, with elevation/README.md)

Do not edit PRIORITY.md, bridges.md, freeway-bridges.md, lrt.md, STATUS.md, draw-map.py, bridge-geometry.json, lrt-tracks.json, DATA-SOURCES.md, ELEVATION.md, MEASUREMENTS.md, STREET-READINGS.md, BLOCKERS.md, RIVER-LEVEL.md, or any existing reference folder. Do not run `analyze-elevation.py`, `write-measurements.py` or `update-handoffs.py`: those rewrite every site.

## Read first

- The inventory row for {CODE} in bridges.md, freeway-bridges.md, or lrt.md, and the matching line in PRIORITY.md.
- The {CODE} object in docs/edmonton-bridges/bridge-geometry.json, or in lrt-tracks.json if it is track. {WAY IDS AND A LINE NUMBER, IF KNOWN.} Read the rest of the object. Compute horizontal WGS84 plan lengths. A clipped approach is not a climb to grade. A plan_length_m is not a structural length.
- docs/edmonton-bridges/reference/R311-dawson/NOTES.md and SOURCES.md for voice and photo rules.
- docs/edmonton-bridges/reference/R307-walterdale/geometry.json for the schema.

## NOTES.md

Short sentences. Cited numbers. Both figures when sources disagree. Do not average. Do not invent a height by adding or subtracting citations. Do not scale a photograph. OSM maxheight and width tags are mapper tags, not deck elevations, unless a published source states the same number.

Sections:

1. Opening: what it is, year, centre, which road, which way the lanes run, and what it is not.
2. Bridge: type, span count and lengths, total length, girder or arch or truss depth, pier count and type, clearance, sidewalks, and any widening or rehabilitation that changed the silhouette.
3. Approaches: each end separately, and each carriageway if they differ. Gradient, elevation change, and where each road meets grade. If unpublished, say so. OSM approach polylines are plan geometry only.
4. Deck: elevation above sea level and the datum; elevation above the river or the road underneath; thickness; width of each carriageway and of the whole crossing; lanes; sidewalk or path width and which side; crossfall; longitudinal grade.
5. Still missing.

Search City of Edmonton, Alberta Transportation, HistoricPlaces, engineering papers, Structurae, Wikipedia (cite its sources), and Edmonton City as Museum. Environment Canada gauge 05DF001 is at the Low Level Bridge and uses a local assumed datum. Do not convert a gauge reading into a geodetic deck elevation unless a source already does so.

## Photos

Open licence only (CC or public domain). Need the elevation, the piers or supports, the deck, and both approaches if open frames exist. Neighbouring structures may appear in the distance; say which structure is which. SOURCES.md table: file, what it shows, URL, licence. Not-open images are URL only under "Not downloaded". A 1920 px Wikimedia thumbnail is acceptable if you say so. Skip near-duplicates.

## Street photos (Mapillary)

Gather street-level photos from Mapillary after the open-licence photos, into `street/`. They are reference for what a driver or passenger sees at the structure and its approaches, not for the finished deck.

- Key: `D:\Code\msfs-airports-agents\.mapillary.txt` (one line, gitignored). Read it in the shell and send it only as an `Authorization: OAuth <key>` header. Never print it, never put it in a URL, a file, NOTES.md, SOURCES.md, or a commit. If the file is missing, say so in the return and skip this section.
- Query `https://graph.mapillary.com/images` with `bbox` (min lon, min lat, max lon, max lat) around the structure's mapped geometry from `geometry.json`, plus about 150 m. Keep each bbox small (about 0.02 degrees of longitude by 0.012 of latitude); split larger areas into tiles. Fields: `id,captured_at,computed_geometry,is_pano,creator,thumb_1024_url`.
- Skip panoramas and images with no thumbnail. Take up to four images nearest the structure, at least 30 m apart. Download each `thumb_1024_url` (no key needed) to `street/mly-<id>.jpg`. Do not scale.
- The API did not return a licence for these images in 2026-11-23 tests. Record that, and record Mapillary's default (CC BY-SA 4.0) as unconfirmed. Keep the creator username for attribution.
- `street/SOURCES.md`: a short note on the licence, then a table: file, captured date (UTC), creator, distance to the structure in metres, and the Mapillary page `https://www.mapillary.com/app/?pKey=<id>`. Say which images show the structure and which only its approaches.
- Add one line to the structure's `SOURCES.md` pointing at `street/`.
- If the query returns nothing usable, write that in `street/SOURCES.md` and in the return. Do not invent images.

## geometry.json

code {CODE}, name {NAME}, centre {CENTRE AS [lat, lon]}, crs EPSG:4326, coordinate_order [lat, lon], geometry_source, geometry_retrieved {DATE}. plan_length_m is horizontal WGS84 along the nodes, one decimal. Decks, approaches, and paths that belong to this structure. Drop ways that are a different code, and say so in dropped_note. No invented elevations.

Numbers are unique across every prefix. Yellowhead is 58–87, the North Saskatchewan is 284–332 and Whitemud is 333–343 (see `RENUMBERING.md`); the other bridges are 27–57, 92–136 and 281–283. Stops are 137–189 and track sections are 190–253. Do not invent a new code. The next free number is in `docs/edmonton-bridges/draw-map.py` (the comment above `_NUMBERS`). Use that number for a new structure, and say in the return that you took it.

## Elevation and aerial, after geometry.json exists

From `docs/edmonton-bridges/`, run `fetch-site-data.py {SUBSTRING}` with only your folder's code (`H38`, not a bare `H`, which would fetch every Henday site). It writes the City 2019 aerial and the 2018 LiDAR clips. Both are gitignored; keep `aerial/ortho-2019.json`.

Sample only your own clips. Write `elevation/README.md`: CGVD2013 metres, DTM ground at the centre, DSM median along each deck centreline, and a river surface only if the clip holds one. Put the same numbers in NOTES.md as 2018 LiDAR. Do not average them with published figures.

- The DSM is first-return: rails, catenary and traffic add up to 1 m, and a deck under another deck is invisible.
- Rise is DSM minus DTM, not clear height. Subtract the deck depth before you state a clearance.
- River levels are in `RIVER-LEVEL.md`. Do not convert a gauge stage unless you use that file's zero.
- Aerials are measuring reference only; their licence is not confirmed.

## Shell

Use the Bash or PowerShell tool as the harness provides them. Run Python from the scratchpad venv with `-I`, as in `fetch-site-data.py`. Do not write into the repo except the paths above.

## Return

Files written, open-licence photo count, Mapillary image count and whether any showed the structure, span lengths and any heights with sources, the LiDAR numbers you sampled, how carriageways or neighbouring ways were split, and the still-missing list. Do not commit.
