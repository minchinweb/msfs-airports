# R312 Capilano and the Capilano Drive decks (C120 to C123): Tier 2 handoff

Built 2026-12-14. Five models, all built with `build.bat bridges` (exit 0, `_RPTErrors.xml` empty). **None has been seen in the sim.**

| Code | Module | Model | Source of spans |
| --- | --- | --- | --- |
| R312 Capilano Bridge | `tools/site_r312.py` | `br_r312_capilano` | Alberta 76741-1 (B112): 45.7, 61, 76.2, 61, 45.7 m |
| C120 106 Avenue | `tools/site_c120.py` | `br_c120_106_avenue` | 76765-1 (B111): 19.8, 48.8, 13.7 m, PB |
| C121 Ada Boulevard | `tools/site_c121.py` | `br_c121_ada_boulevard` | 76880-1 (B114): 22.9, 48.8, 22.9 m, FR steel rigid frame |
| C122 112 Avenue | `tools/site_c122.py` | `br_c122_112_avenue` | 02428-1 (B139): 13.4, 33.5, 13.4 m, FC |
| C123 Grant Moellmann | `tools/site_c123.py` | `br_c123_grant_moellmann` | 81772-1 and -2 (B270, B271): one 51.4 m WG span each |

## R312

- One 29.3 m deck carries the west path, three southbound lanes, a concrete median, and three northbound lanes. It is 289.6 m between abutments, centred on the southbound way 22916482 and on the OSM outline 642360971.
- It has red girders (six lines, 3.0 m) behind a tall cream fascia. Each of the four piers has two tapered rectangular shafts, with a low wall between them where the 2018 ground is at the water.
- Light standards stand on brackets outside the fascia every 38 m on both edges. The deck top is a quadratic through the 2018 first returns. Datum is 611.85 m, the 2018 water surface.
- `terrain.RIVER` has a flatten polygon under the river run and grass on the banks.
- Sourced: spans, gross and clear widths, WG, and the 2004 deck replacement (Alberta export, ISL). Girder colour, fascia, pier shafts, west railing, plain east parapet and lamp brackets are from the 2014 Commons photograph.
- Assumed: the split of the cross-section, girder depth and count, fascia depth, shaft size and spacing, wall height, lamp spacing, and which piers stand in water.

## C120 to C123

These are configurations for `tools/interchange.py`. Plan is from OSM, heights from the 2018 LiDAR (`elevation/c12x-samples.json`, written by `site_c12x.sample()`), and spans from the Alberta export. Abutment and pier stations come from `interchange._solve`. The approach fills are drawn as at the other interchange sites.

- **C120.** One structure drawn as two 11.45 m halves that meet midway between the eastbound and westbound lines. Two round columns per half. Girders are concrete, capped at 2.2 m. The 5.3 m clearance is the OSM `maxheight` tag (a mapper tag). The soffit comes out 5.4 m above Gretzky Drive.
- **C121.** A green steel girder on two slant legs that land on the side slopes. This uses the new opt-in deck key `legs`, the run per metre of drop, set to 0.8 (assumed). The 2021 repaint colour is not published, so the 2018 green is kept. The road is two-way, but `interchange.py` draws white one-way dashes. The chain uses reversed ways (negative ids, a new opt-in in `interchange.chain`).
- **C122.** Two 16.6 m halves on FC girders (1.27 m, the manual's maximum FC depth). Four columns per pier. The eastbound pier line is shifted 3 m (`shift=-3.0`) so that the projected westbound piers clear Gretzky Drive by 1.3 m. The 2026 to 2027 rehabilitation (new rails, north path) is not drawn.
- **C123.** Twin single 51.4 m spans, solved separately on each line, so they are staggered by the 48° skew. Girders are grey; WEATHERING_STEEL is blank. The soffit is 7.4 m above the Capital Line and CN tracks, against a published theoretical clearance of 7.0 m. The LRT shared path climbs the bank near the south-west abutment and has only about 3 m under the deck end there.

`interchange.py` changes are opt-in. Sites that do not use negative ids or `legs` produce the same output as before.

## Sim-side checks for William

- R312: deck ends against the valley slopes, the datum against the sim river, the shafts reaching the bed. Check that the cream fascia reads from the river.
- C120 to C123: the sim's own Gretzky Drive and the approach fills meeting the decks; the C121 legs landing on the slope rather than in the air or buried; the C123 stagger and the tracks under it.
