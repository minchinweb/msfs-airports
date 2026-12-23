# Y82 Yellowhead / 17 Street: Tier 2 handoff

Built 2026-12-14: `scenery-edmonton-bridges/tools/site_y82.py`, a configuration for `tools/interchange.py` (the H50 code). Model `br_y82_yellowhead_17_street` (about 11,600 polygons, 1 chunk, automatic LODs), placed at 53.5700, -113.3631 with datum altitude 640.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled, and what is not

- **B133, the north 17 Street deck (Alberta 76653-1)** over Yellowhead westbound and H50's ramp 478369253. Three spans: 16.8, 32.0 and 18.3 m (the export lists them in the other order). Clear roadway 15.2 m, two lanes, railings both sides, grey steel beams on three-column concrete piers.
- **The three CN rail bridges.** Each is a ballasted girder deck with ties, rails and handrails, on two-column concrete bents:
  - 76655-1 (B134): Camrose Subdivision over Yellowhead eastbound. Spans 15.2, 27.4 and 12.2 m.
  - 82181-1 (B058): Brettville leg over westbound. Spans 10.4, 21.4 and 12.6 m (the export's order reversed).
  - 73798-1 (B050): Camrose over westbound. Spans 9.8, 21.3 and 9.8 m.
- **B142, the south 17 Street deck (Alberta 76654-1)** over Yellowhead eastbound. Three spans: 15.2, 30.5 and 12.2 m. Clear roadway 15.2 m, drawn like B133. Deck top 654.68 m against a DSM median of 654.80 m. Soffit clearance about 6.1 m against the published 5.4 m.
- **Approaches.** 17 Street runs from 116 Avenue over both decks to its north end on a 4:1 embankment. The Camrose and Brettville lines run on 2:1 fill with ballast and rails, using the rail chains in `interchange.py`.
- **Both 17 Street decks are closed.** The City closed them on 22 October 2026, began demolishing B142 in late October 2026, and takes B133 down in 2027. Replacement decks B533 and B534 follow in 2028; no dimensions are published. **On 2026-12-14 William asked to keep both closed decks in the model for now**, as the 2018 LiDAR shows them. When the replacements open, remove B142 and B133 from `DECKS` and model B533/B534.
- **Not modelled either:** Yellowhead Trail itself, H50's ramps (H50 draws them) and the river bridges R316 to R318.

## Sourced

- **Plan:** OSM, checked on the 2019 aerial (`tools/overlay.py y82 Y82-yellowhead-17-street`). Every deck and line sits on its photo band.
- **Heights:** 2018 LiDAR (`elevation/y82-samples.json`). Deck tops against the DSM footprint median:

  | Deck | Model | DSM median |
  | --- | --- | --- |
  | B133 | 655.15 | 655.26 |
  | CN76655 | 653.15 | 653.18 |
  | CN82181 | 652.73 | 652.72 |
  | CN73798 | 652.36 | 652.50 |

- **Spans, clear roadway and clearances:** the Alberta Structure-Export.csv (`geometry.json`, `alberta_structures`).

## Assumed (flagged)

- **Pier stations:** `interchange._solve`, the same search as H50.
  - The two 1950s CN bridges take 0.5 m shoulders beside the roads under them, because those roads were built through the existing spans. With the default 3 m allowance no layout fits.
  - CN73798's west pier still falls 1.6 m inside the assumed width of H50's ramp, which is within OSM's positional error. Its 9.8 m side spans cannot hold both westbound and the ramp otherwise.
  - CN82181's piers clear the roads by 0.0 m.
- **Girder depth:** span / 20 for B133 (capped at 1.5 m) and span / 12 for the rail decks.
  - B133's soffit clears Yellowhead by about 5.8 m against the published 5.5 m.
  - The build report's least clearance for B133 (2.8 m) is sampled at H50's ramp crossing. OSM puts that crossing at the foot of B133's north abutment slope, where the bare earth is 650.4 m; the ground under the north span is about 647.6 m.
  - The rail decks clear 5.6 to 7.4 m against the published 4.7 to 5.5 m. The 1950s girders may be deeper than modelled.
- **Rail decks** are drawn ballasted. Alberta records the rail decks as timber.
- **The export's span type RB** is not defined. B133 is drawn as grey steel beams.
- **Other assumptions:** column counts, 4.5 m track centres, 2:1 rail fill.

## Sim checks for William

- Both 17 Street decks against the sim's own 17 Street, which may already show the closure or demolition.
- The rail fill and track against the sim's own railway, which may draw over or under it.
- Whether the piers of the CN bridges stand clear of the westbound lanes and H50's ramp.

## Rebuilding

`python -I -c "import sys; sys.path.insert(0, 'scenery-edmonton-bridges/tools'); import site_y82; site_y82.sample()"`, then `python -I scenery-edmonton-bridges/tools/gen_bridges.py y82`. The LiDAR clips are gitignored (`fetch-site-data.py Y82`).
