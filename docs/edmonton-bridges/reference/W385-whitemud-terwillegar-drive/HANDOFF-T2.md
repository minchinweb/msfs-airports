# W385 Whitemud / Terwillegar Drive: Tier 2 handoff

Built 2026-12-26: `scenery-edmonton-bridges/tools/site_w385.py`, a configuration for `tools/interchange.py`, with lane lines from `tools/deck_marks.py`. Model `br_w385_whitemud_terwillegar_drive` (LOD vertices 10060 / 2500 / 948), placed at 53.4825, -113.5703, datum 664.00 m. **Not compiled into the package and not seen in the sim.**

Terwillegar Drive over Whitemud Drive: two bridges, one for each direction.

| Deck | Alberta | Spans (m, along travel) | Deck edges off the OSM line (m, left +) | Skew (m along per m left) |
| --- | --- | --- | --- | --- |
| S | 79646-2 | 26.4, 26.3 | -5.8 to 9.8 | 0.125 |
| N | 79646-1 | 24.4, 25.9 | -6.6 to 5.3 | 0.115 |

- The LiDAR blurs the narrow gap between the bridges; the inner edges come from the aerial.
- Single-column piers, as in the 2010s street photo.

**Sourced:** plan from OSM; levels from the 2018 LiDAR; deck outlines checked on the 2019 City aerial; spans, girder type and widths from the Alberta export.

**Assumed:** girder count and depth, column count and size, slopes, lane lines at 3.6 m, no lamps.

## Sim checks for William

- Every road meets its deck without a step.

## Rebuilding

`python scenery-edmonton-bridges/tools/gen_bridges.py w385` (needs shapely). To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py W385-whitemud-terwillegar-drive` and then `python scenery-edmonton-bridges/tools/site_w385.py --sample`.
