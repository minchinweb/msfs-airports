# Q96 QE2 / Airport Road: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q96.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q96_qe2_airport_road` (LOD vertices 15276 / 2500 / 948), placed at 53.3088, -113.5489, datum 718.00 m. **Not compiled into the package and not seen in the sim.**

Airport Road over the QE2 (Highway 2) at Edmonton International: one four-span concrete structure (1980) with a carriageway each way.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| W | 75066-1 | 45.1, 45.1, 45.1, 45.1 | -4.91 to 4.55 | 0.0 |
| E | 75066-1 | 45.1, 45.1, 45.1, 45.1 | -6.38 to 4.55 | 0.0 |

- Rebuilt 2026-12-26 on the 2018 LiDAR (NRCAN-Edmonton_2018-1m). The first version used a 30 m model and sat about 1.6 m too low.
- The City aerial does not reach this site.
- The concrete piers are single hammerheads, as in the street photos.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export; piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps every 45 m on the north side (street photos show them on the bridge, not their exact places) and the median barrier.

## Sim checks for William

- Airport Road meets its deck without a step.
- The piers stand clear of the QE2 and both ramps.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q96` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q96-qe2-airport-road` and then `python scenery-edmonton-bridges/tools/site_q96.py --sample`.
