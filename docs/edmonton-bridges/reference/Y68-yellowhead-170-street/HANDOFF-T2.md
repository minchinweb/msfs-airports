# Y68 Yellowhead / 170 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y68.py`, a configuration for `tools/interchange.py`. Model `br_y68_yellowhead_170_street`, placed at 53.5742, -113.6153 with datum 675.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

- Alberta 79483-1 (1983): 170 Street over Yellowhead Trail, two spans of 31 and 35.6 m.
- Alberta 78239-1 and -2 (1983): the two 160.7 m bridges over the CN tracks just north, five spans each.
- 170 Street between them and up to 150 m past each end.

NOTES.md and geometry.json list the CN bridges as excluded. They were added because they stand 85 m from the Yellowhead deck, on the same road.

## Sourced

- **Plan:** OSM, checked on the City 2019 aerial.
- **Heights and deck edges:** 2018 LiDAR (`elevation/y68-samples.json`). Decks at about 687.0 m over Yellowhead and 692.3 m over the tracks at the lowest pier.
- **Spans, widths, clearances:** Alberta export. Least clearance in the model against the published figure: 5.7 against 5.8 m over Yellowhead, 7.7 against 7.3 m over the tracks.

## Assumed

- The fifth CN span, 27.2 m, is what the export's four listed spans leave of the total length. The order of the spans is taken from the south for the northbound bridge and from the north for the southbound; they are close to symmetric.
- The Yellowhead bridge is one deck in reality. It is drawn as two road halves and a footway deck. The longer span is taken as the north one.
- Skews of 21 degrees over Yellowhead and 18 degrees over the tracks, from the joints on the aerial; Alberta lists none. Girders 1.7 and 1.9 m deep, two or three columns per deck, no lamps or sign gantries.

## To check in the sim

1. The CN bridge piers against the sim's tracks. OSM maps three tracks close to the bridge; the aerial shows more, with rail cars on them.
2. The approach roads against the sim's ramp intersections between the two bridges.
