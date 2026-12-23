# Y80 CN over 50 Street: Tier 2 handoff

Modelled 2026-12-22: `scenery-edmonton-bridges/tools/site_y80.py`, a configuration for `tools/interchange.py`. Model `br_y80_cn_50_street`, placed at 53.58353, -113.4183 with datum 651.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 82248-1 (B280, 1996): the two-track CN Wainwright Subdivision over 50 Street, 130 m north of Y79. Four spans of 13.9, 17.4, 17.4 and 13.9 m. The rail fill runs 60 m each way. 50 Street is left to the sim.

## Sourced

- **Spans and width (10.1 m):** Alberta. The piers fall in the median, beside the west curb, and between the road and the path on the east, as on the City 2019 aerial.
- **Position:** the 2018 LiDAR puts the deck about 1 m south of the OSM tracks, so the deck and both tracks are set there.
- **Heights:** 2018 LiDAR (`elevation/y80-samples.json`). Track bed at about 659.0 m, 50 Street at about 651.7 m.
- **Piers and beams:** a 2014 street photo (`street/`) shows two rectangular shafts per pier with no cap, concrete box beams, and a 5.5 m clearance sign. The model clears the road by 5.5 m.

## Assumed

- Six beams, drawn as girders. The shafts are 1.3 m by 3.3 m.
- The small refuge bays on the railing are left out.

## To check in the sim

1. Whether the sim's terrain has the dip in 50 Street under the bridge.
2. The sim's own tracks against the modelled track bed.
