# Q96 QE2 / Airport Road: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q96.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q96_qe2_airport_road` (LOD vertices 15836 / 2500 / 948), placed at 53.3088, -113.5489, datum 718.00 m. **Not compiled into the package and not seen in the sim.**

Airport Road over the QE2 (Highway 2) at Edmonton International: one four-span concrete structure (1980) with a carriageway each way.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| W | 75066-1 | 45.1, 45.1, 45.1, 45.1 | -5.65 to 4.55 | 0.0 |
| E | 75066-1 | 45.1, 45.1, 45.1, 45.1 | -5.65 to 4.55 | 0.0 |

- No 1 m LiDAR and no City aerial reach this site. Levels come from NRCan's 30 m model (MRDEM): ground 718.1 m under the bridge, approach road about 725.6 m at the abutments. Alberta's 7.9 m deck height puts the deck at 726.0 m, which agrees.
- The abutments are centred on the OSM way. The piers then stand clear of the QE2 and both ramps, as in the street photos.
- The concrete piers are single hammerheads, as in the street photos.

**Sourced:** plan from OSM; levels from NRCan's 30 m model and Alberta's deck height; spans, girder type and widths from the Alberta export; piers and barriers from street photos.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, lamps every 45 m on the north side (street photos show them on the bridge, not their exact places), the median barrier, and all levels as described above.

## Sim checks for William

- All levels: this is the only bridge in this set not measured on LiDAR. Check the deck ends against the sim's road and the ground at the abutments.
- The clearance over the QE2.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q96` (needs shapely). To redo the levels, run `python scenery-edmonton-bridges/tools/site_q96.py --sample`.
