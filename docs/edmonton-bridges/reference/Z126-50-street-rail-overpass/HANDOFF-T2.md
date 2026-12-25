# Z126 50 Street rail overpass: Tier 2 handoff

Built 2026-12-24: `scenery-edmonton-bridges/tools/site_z126.py`, a configuration for `tools/interchange.py`. Model `br_z126_50_street_rail` (6,152 polygons, 1 chunk, last LOD 948 vertices), placed at 53.51813, -113.41848 with datum altitude 670.00 m. The package builds (exit 0). **Not seen in the sim.**

| Deck | Alberta | Spans (m) | Skew | Deck edges off the OSM line (m, left +) | Soffit clearance (model / Alberta) |
| --- | --- | --- | --- | --- | --- |
| NB | not in the export | 36, 36 (assumed) | 39 degrees | -7.8 to 6.5 | 7.6 over the rail bed / unknown |
| SB | not in the export | 36, 36 (assumed) | 39 degrees | -9.9 to 6.5 | 7.6 / unknown |
| PATH | not in the export | on the NB deck | 39 degrees | -2.1 to 1.95 | 7.8 / unknown |


The northbound bridge opened in September 2024 and the southbound one in December 2025, so neither is in the 2018 LiDAR or the 2019 aerial. The levels are designed in `site_z126.py`: 7.1 m from rail to girders, a crest at 680.7 m, and grades of up to 4.4 % (south) and 5.8 % (north) that meet the 2018 street level 270 m south and 330 m north of the bridge. That gives about 11 m of fill on the centre line, as published, and walls up to 12 m where the ground beside them is lower.

**Sourced:** plan, outline and skew from OSM; two spans, steel girders, column piers between the track and 82 Avenue, lanes, sidewalk, path and retaining walls from the City's pages and photos; about 70 m long with fills up to 11 m from a conference abstract.

**Assumed:** **all levels**, span lengths, girder count and depth, column sizes, wall lines.

## Sim checks for William

- The approach heights and grades against a recent photo or a drive over it.
- Traffic: the sim's cars probably still use the old street level, inside the walls.
- The yard tracks east of the bridge are not cut by the exclusion area.
