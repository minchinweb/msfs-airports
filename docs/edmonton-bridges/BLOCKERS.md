# Bridges: remaining blocking items

Written 2026-10-14, revised 2026-11-23 after the data refetch (NRCAN gap-fill, DEMs and aerials on disk for every reference folder), and after the LiDAR measurements, the street-photo readings and the merge of the other session's review (commit c5f3a92; the note was removed 2026-11-23). Per-site detail, item by item, is in `reference/<site>/OPEN-QUESTIONS.md` (21 files); this file ranks what is left by who or what can clear it. Codes are those in `PRIORITY.md`. Companion files: `DATA-SOURCES.md`, `RIVER-LEVEL.md`, `ELEVATION.md`, `MEASUREMENTS.md`, `STREET-READINGS.md`.

## 1. Cleared by the data

- **Deck elevation ASL, water level, datum** (the number one blocker in every handoff and in the other session's review): answered at 2018 LiDAR accuracy for R304, R305, R306, R307, R308, R309, R311, G116, G117, G119, N258, N259, N260, F256 (terrain), B255, V257, and approximately for T133 and Z125 (the old structures). The High Level check matches the handoff's own figure (47.54 m against 47.55 m).
- **2026-11-23 refetch:** the NRCAN gap-fill changed none of the deck, river or ground figures already in `ELEVATION.md` for the 21 downtown sites. Eight more reference sites now have deck heights at 2018 accuracy (the ones with no per-site `OPEN-QUESTIONS.md`): H39 691.5 m (20.4 m above the river), H52 717.9 m (24.1 m), R302 637.8 m (19.4 m), R316 632.4 m (22.3 m), R317 634.1 m (24.0 m), R318 651.5 m rail deck (41.6 m), W337 628.2 m (10.1 m), Y86 677.3 m (10.2 m). They are not in `PRIORITY.md`, so they are not blockers for the current models.
- **Clearance and ground under the road and ravine bridges:** G116, G119, N258, N259 and N260 carry a deck top 5.4 to 8.4 m above the road below, so about 4 to 5 m clear after the deck, matching the mapped `maxheight` tags. G117 is 14.4 m (median) and up to 23.6 m above its ravine; T133 8.0 m; Z125 9.1 m (old structure).
- **Overall deck widths** (plus or minus 1 m): N258 11.5 m, N259 13.0 m, G117 24 m, T133 18 m (matches the old 18.4 m), R304 19 m, R308 26 to 27 m. Not usable for trusses and arches (R305, R306, R307, R310, R311).
- **High Level (R306):** spans, river-pier heights and tower-bent heights read from the 1914 plate (`R306-high-level/NOTES.md`).
- **B255:** ground at the building edge 666.8 m, roof maximum 48.1 m above it (the published 47.7 m is probably to the tallest point). This replaces the earlier note that put the ground at 614 to 640 m.
- **B254:** apex positions of the four pyramids, from the DSM peaks (`P152-muttart/B254-conservatory/OPEN-QUESTIONS.md`).
- **Valley Line ramp:** William decided R310 owns it and runs it to the edge of the P152 stop. The join is the two ramp-way ends at 53.536207, -113.480002 and 53.536104, -113.4801 (`R310-tawatina/OPEN-QUESTIONS.md`).
- **Street-level detail** for G116, G117, G119, N258, N259, N260, T133, R308, R309, R311 (railing types, barriers, lamp type, lane layout): `STREET-READINGS.md`.

## 2. Data that does not exist yet (not fixable by more measuring)

The 2018 LiDAR and the 2019 aerial predate these structures, and the 2024 LiDAR mosaic repeats the 2018 values there.

| Site | What is missing |
| --- | --- |
| R310 Tawatinâ | Every vertical figure: deck elevations, pylon height, pier and span layout, the finished ramp grade. **The R310 deck row in `ELEVATION.md` is not a deck.** Needs drawings, an as-built, or photos with a scale. |
| P152 Muttart stop | Platform elevation (about 622 m, at grade, unverified), canopy plan, the storage track. |
| Z125 Wellington | Which girder was built; the finished deck, span and width. The data shows the old arch. No Mapillary frame within 250 m. |
| T133 Stony Plain | The new girders and the Valley Line West deck. The data shows the old bridge (which does agree with the published 18.4 m width and 6 m clearance). |
| F256 Funicular | Heights of the finished structure (terrain is answered). |

## 3. Can be measured from the files we hold, not done yet

Done 2026-10-14 (see `AERIAL-READINGS.md`; all street frames are now read in `STREET-READINGS.md`): pier stations for R304, R309 and R311, hanger count and joint stations for R307, B255 roof peaks, the N259 McDougall Hill way.

| Item | Sites |
| --- | --- |
| Pier and abutment positions from the aerial: only where the pier or its cap shows (a solid girder or box deck hides it) | R306 (check the plate), G119 (two columns seen from the road), T133 and N258 (column count; likely hidden) |
| Truss depth and panel counts (the orthophoto is rectified to the ground, so tall features are displaced: use the DSM or photos) | R309, R311 |
| Separate the individual decks where several sit at the same level (raised width merges them) | G116, N260, R304 |

## 4. Needs the sim (only William can clear these)

| Item | Sites |
| --- | --- |
| Does the sim's terrain or water clip the piers and abutments or the ravine cut? Test with a box at the lat/lon. | R304, R309, G116, G117, G119, N258, N260, T133, Z125 |
| High Level terrain cut: the sim has it as a solid ridge (answered by William), so lower or cut the terrain under the span. | R306 |
| Datum check: the LiDAR is CGVD2013; compare the sim's ground height at a bridge end with `elevation/README.md`. The CYXD runway gives a no-sim comparison. | all |
| P152 heading check (49 degrees true, within 2 degrees). | P152 |
| Texture overlap: no bridges are drawn in the sim, but some show as bridge-shaped marks in the aerial texture where they cross land. | all |

## 5. Needs photos, drawings or documents

None of these can come from LiDAR or road-level photos.

| Item | Sites |
| --- | --- |
| Girder, slab or truss depth and the underside (road-level frames cannot see it; G119 is the only site seen from below and only roughly) | G116, G117, G119, N258, N259, N260, T133, Z125, R304, R308, R309, R311, R305 |
| Pier stations and plan size of shafts, where the deck hides the piers | R305, R308 (R304, R309, R311 done from the aerial); shaft heights at R305, R308, R309, R311 (R306 done) |
| Abutments only, or piers? | N259 |
| Plan tables: lane, shoulder, sidewalk and barrier widths as designed | G116, G117, G119, N260, R308, R307, R309, R311, Z125 |
| R310: pylon height, as-built pier count and spans, finished ramp | R310 |
| Which structures the Journal's two 1971 approach bridges are | R308 |
| B126 wording (Scona or Connors) | N260 |
| Platform width, canopy size | P152 |
| B254: berm height, glass-line sill, support-house pitch and count | B254 |
| Roof colour from a recent photo (copper, steel or grey, paint spec) | B255, R304, R311 |
| R305: the University tunnel mouth, the soffit-to-walkway distance, which part is the river spans | R305 |
| V257: freeboard and the deck line; a view from above | V257 |
| F256: the as-built length along the rails | F256 |

## 6. Night lighting still missing

Photos exist and are described for R306, R305, R307, R309, F256, P152, B255. **No usable night photo for R308, R310, R311, R304, G116, G117, G119, T133, Z125, N258, N259, N260, V257.** Street-level frames are daytime, so they show the lamp fixture (curved-arm cobra-head, grey) but not the colour. The R309 night frames are from 2006 and 2009. A lamp specification for the City street lights would settle the road bridges in one go.

## Suggested order

1. The section 3 measurements (pier positions, spans, truss geometry, roofs). Needs no one else.
2. The section 4 datum check, then the in-sim clipping tests.
3. Source documents for section 5, in the order of `PRIORITY.md`, starting with the structures whose heights are in no data (R310, then Z125 and T133).
