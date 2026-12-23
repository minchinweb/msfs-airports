# H50 Henday / Yellowhead east: Tier 2 handoff

Built 2026-12-14: `scenery-edmonton-bridges/tools/site_h50.py` (road and embankment code shared with `site_h39.py`, deck with `t2lib.girder_deck`). Model `br_h50_henday_yellowhead_east` (about 35,400 polygons, 3 chunks, automatic LODs), placed at 53.570, -113.345 with datum altitude 660.00 m. The package builds (exit 0). **Not seen in the sim.**

## Update 2026-12-23: deck edges, and the bridges-refs branch

The `bridges-refs` branch had its own H50 reference and model (2026-11-09). Its model estimated the spans, so this one stays. Its deck outlines, street frames, LiDAR notes and posted clearances were merged into this folder. Checking the decks against its OSM outlines and against the edges in the 2018 LiDAR led to these changes:

- **Off-centre decks.** The two sources agree that most decks sit 1 to 4.5 m to one side of their OSM lines. S4, NW2, ES9, N650, S650, NW650, N78, N3 and S78 now have measured edges (`t`), and the approaches meet them (`APPROACH_T`). NW1, NW3 and SE7 stay centred (the sources disagree, or show them centred).
- **Width.** Those decks were drawn at Alberta's clear roadway. They are now 1.1 m wider, for the barriers.
- **N-3 and 78972 S-2 are one deck each.** They were drawn as two (N3r, S78r). On S-2 the two overlapped in the same plane, and on N-3 a barrier stood where the road has only paint. The model now has twelve decks for the twelve structures.
- **Posted clearance** (Alberta vertical-clearance list): Highway 16 under the Henday 7.1 m both ways, and 5.9 m on the eastbound ramp to the Henday northbound. The model has 7.3 m under N3 and 7.8 m under S4.

Median deck tops are still within 0.16 m of the DSM and no pier stands in a road. The tables below are the 2026-12-14 ones, except where they say otherwise.

## Review: was there enough?

The 2026-11-23 brief had no structure data: no inspection, no span, no clearance, and no railway. Added on 2026-12-14:

- **Alberta Structure-Export.csv**, files 76652, 76650 and 78972. It lists twelve 2016 decks in service, with span lengths, girder type, clear roadway and theoretical clearance. The locations match Alberta's geospatial structures layer. Stored under `alberta_structures` in `geometry.json`. No BIM inspection PDFs are published for these files (HTTP 404), so column counts and girder lines are not known.
- **OSM API**: the ramp chains, both Henday carriageways, the Yellowhead carriageways and the rail lines, stored under `ramps_added_2026_12_14`. Ways that leave the box keep only their nodes inside it.
- **The rail lines.** The brief said none was mapped. The CPR (Scotford Subdivision) and its sidings pass under the south decks (file 76650) beside the Highway 16 WS ramp. CN's Clover Bar yard tracks pass under the north decks (file 78972). `railway_note` in `geometry.json` is corrected.
- **2018 LiDAR and 2019 aerial clips** (gitignored) via `fetch-site-data.py H50`. The City's 2019 orthophoto is blank south-east of the interchange (the county side).

The "12 bridges" that Roads & Bridges gives for the northeast system interchange (see the H39 notes) match the twelve structures here. Files 76339 and 76649 (Highway 16 and the Broadmoor ramps, just east) are Y83 and are not in this model. File 77416 (Henday over Petroleum Way, 53.559) is H282 (`site_h282.py`), a separate model whose roads join this one's to the south.

## What is in the model

Twelve girder decks for the twelve structures (fourteen until 2026-12-23). N-3 and 78972 S-2 each carry two OSM lines, the Henday and a ramp lane, on one deck.

| Deck | Alberta | OSM way | Spans (m) | Girders | Over |
| --- | --- | --- | --- | --- | --- |
| N3 | 76652-3 N | 220972750, 103573720 | 39.4, 36.7, 23.6 | NU | Highway 16 both ways, the EN loop, the Hayter ramp |
| S4 | 76652-4 S | 32833848 | 40.8, 36.7, 23.6 | NU | the same |
| NW1 | 76652-5 NW1 | 103485475 | 50.0 | WG | the EN loop |
| NW2 | 76652-6 NW2 | 103485477 | 62.2, 57.3, 85.7, 62.0, 48.4 | WG | Henday both ways and Highway 16 both ways (17.2 m clearance) |
| NW3 | 76652-8 NW3 | 496879047 | 56.6 | WG | the Hayter Road ramp |
| SE7 | 76652-7 SE | 103485473 | 47.7, 67.1, 91.9, 78.6, 66.6, 63.6 | WG | Henday and Highway 16 |
| ES9 | 76652-9 ES | 103485451 | 52.0 | WG | the ramp from 17 Street |
| N650 | 76650-4 N | 103573718 | 36.0, 30.0 | NU | WS ramp and CPR |
| S650 | 76650-5 S | 32832866 | 36.0, 36.0 | NU | the same |
| NW650 | 76650-6 NW | 245395445 | 33.2, 40.2 | NU | the same |
| N78 | 78972-1 N | 375939122 | 40.0, 51.0, 26.0 | NU | CN Clover Bar yard, Hayter Road |
| S78 | 78972-2 S | 103485478, 984139010 | 30.0, 45.0, 28.0 | NU | the same |

- **WG decks**: weathering-steel (rust) girders. Each pier is a single round column with a hammerhead cap, as in the Commons night photo (`photos/h50-henday-yellowhead-interchange-edit1.jpg`).
- **NU decks**: concrete girders, with rows of three or four columns under the Henday decks.
- **Roads**: eleven chains on 4:1 grass embankments with edge lines. Both Henday carriageways run about 410 m past their outer decks, or to the edge of the box. The ramp chains are nw, se, se_w, es, en (the EN loop), wn, ws, hayter and ee. As at H39, a road less than 0.8 m above its side ground sinks below the terrain.
- **Not modelled**: Highway 16 itself and the rail lines (the sim draws them), MSE walls, guardrail, sign gantries, ramp lamps.

## Sourced

- **Plan:** OSM. Checked on the 2019 aerial where it has coverage (`tools/overlay.py h50 H50-yellowhead-east`). Every chain and deck sits on its photo band.
- **Heights:** 2018 LiDAR. Each deck top is a robust quadratic fit to the first returns along the deck, minus 0.12 m. First returns more than 1.5 m from the median are dropped first, because NW2 and SE7 cross 10 m above the Henday decks. Roads are the bare-earth crown minus 0.1 m. Samples are in `elevation/h50-samples.json`.
- **Alberta export:** spans and span count, girder type, clear roadway (deck widths) and the theoretical clearance under each deck. SE-7 has six spans, but the export has columns for only five. The sixth (63.6 m) is derived as the nominal 415.5 m less the five listed. The LiDAR shows open deck to the end of the OSM line, which fits six spans.
- **Girder depth:** span / 22 (WG) or span / 20 (NU), within a per-deck cap. It is reduced where needed so the soffit keeps the published clearance over every road under the deck. The least modelled clearances are within 0.1 m of the published figures. S4 is 7.8 m against 8.3 m and S650 is 7.5 m against 7.83 m: there the LiDAR deck is too low for both the span depth and the clearance. N78 and S78 have about 1 m to spare.

## Assumed (flagged)

- **Abutment and pier stations.** No drawings are available. `_solve` tries both span orders and steps the abutment along the OSM line. Every road and track under the deck must lie between the abutments, with 2 m spare. Piers must clear each road's half-width (lanes plus shoulders, stretched for skew) by at least 1 m. The structure is centred on the crossings, or on its OSM line when the structure is longer than 80 % of the line (NW2, SE7).
  - Least pier clearance: 1.0 to 9 m.
  - At the deck ends, the first-return minus bare-earth gap changes from open to fill within 6 to 12 m of the modelled abutments (checked on N3, S4, NW2, SE7, N78, S650, NW650, ES9).
  - SE7's span order came out reversed from the export, so the sixth span is at its Henday end.
- **Lane lines** are evenly spaced across each deck. On N3 and S78 the real ramp lane is set apart by chevrons, which are not drawn.
- **Other assumptions:** girder line counts, column counts and radii, cap sizes, lane counts on the decks, ramp roadway widths (8.6 m; 11 m on se, wn and ws), 4:1 slopes, lamps on the Henday decks only.

## DSM check (2018, 1 m), deck footprint between the abutments

| Deck | Alberta | DSM p10 | DSM median | DSM p90 | Model top (median) | Model - median |
| --- | --- | --- | --- | --- | --- | --- |
| N3 | 76652-3 N | 668.71 | 669.25 | 680.36 | 668.94 | -0.30 |
| N3r | 76652-3 N | 668.54 | 668.87 | 680.65 | 668.76 | -0.12 |
| S4 | 76652-4 S | 668.95 | 669.66 | 679.33 | 669.27 | -0.38 |
| NW1 | 76652-5 NW1 | 680.71 | 680.90 | 681.14 | 680.75 | -0.16 |
| NW2 | 76652-6 NW2 | 674.86 | 679.10 | 681.09 | 678.91 | -0.19 |
| NW3 | 76652-8 NW3 | 667.01 | 667.93 | 668.87 | 667.79 | -0.15 |
| SE7 | 76652-7 SE | 677.12 | 679.80 | 680.77 | 679.57 | -0.24 |
| ES9 | 76652-9 ES | 666.63 | 666.78 | 667.04 | 666.67 | -0.11 |
| N650 | 76650-4 N | 678.72 | 679.68 | 680.01 | 679.50 | -0.18 |
| S650 | 76650-5 S | 679.03 | 679.41 | 679.77 | 679.29 | -0.12 |
| NW650 | 76650-6 NW | 678.79 | 679.09 | 679.54 | 678.95 | -0.14 |
| N78 | 78972-1 N | 662.18 | 668.05 | 668.17 | 668.00 | -0.05 |
| S78 | 78972-2 S | 667.97 | 668.07 | 668.15 | 668.01 | -0.06 |
| S78r | 78972-2 S | 667.87 | 667.93 | 668.00 | 667.83 | -0.10 |

The high p90 values on N3, N3r and S4 are NW2 and SE7 overhead. The low p10 values on NW2, SE7 and N78 are where the footprint runs off the deck's edge on curves or at the ends.

## Sim checks for William

- The sim may already draw its own decks here and double up, as at H39.
- Highway 16 must pass clear under N3/S4 (about 7.3 to 7.8 m), and the WS ramp and CPR under the 76650 decks.
- Look at the NW2 and SE7 flyovers from the Yellowhead: there should be single columns with hammerhead caps, and no pier in a road.
- Check for z-fighting of the grass slopes along the loops (EN and the ES / es chains) and where the Henday embankment meets the sim's road at the 120 m fades.
- Check how the ends of the WS ramp and the se chain (at Y83's Broadmoor bridges) meet the sim's roads.

## Rebuilding

`python -I -c "import sys; sys.path.insert(0, 'scenery-edmonton-bridges/tools'); import site_h50; site_h50.sample()"`, then `python -I scenery-edmonton-bridges/tools/gen_bridges.py h50`. It needs numpy, Pillow, pyproj, rasterio and shapely (scratch venv). The LiDAR clips are gitignored (`fetch-site-data.py H50` refetches them); the samples are committed.
