# Q94 QE2 / 50 Avenue and Black Gold Drive, Leduc: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_q94.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_q94_qe2_leduc` (LOD vertices 18960 / 10000 / 2500 / 948), placed at 53.2613, -113.5628, datum 729.00 m. **Not compiled into the package and not seen in the sim.**

The QE2 (Highway 2) through Leduc: twin three-span bridges over 50 Avenue (1960) and, 750 m south, twin four-span bridges over Black Gold Drive and the CPKC railway (1961). Codes Q95 and Q93 are these two crossings.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S1 | 75055-2 | 13.7, 15.8, 13.7 | -7.5 to 5.6 | 0.0 |
| N1 | 75055-1 | 13.7, 15.8, 13.7 | -7.1 to 6.0 | 0.0 |
| S2 | 75058-2 | 14.6, 20.1, 20.1, 14.6 | -8.41 to 4.69 | 0.0 |
| N2 | 75058-1 | 14.6, 20.1, 20.1, 14.6 | -6.41 to 6.51 | 0.0 |

- A truck fills the northbound bridge over 50 Avenue in the LiDAR. Its level is read by hand from the lanes beside it.
- The City aerial does not reach Leduc, so lane lines and piers are not checked on one.

**Sourced:** plan from OSM; levels, deck edges and deck ends from the 2018 LiDAR; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Both pairs meet the QE2 without a step.
- The railway under the south pair.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py q94` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py Q94-qe2-leduc` and then `python scenery-edmonton-bridges/tools/site_q94.py --sample`.
