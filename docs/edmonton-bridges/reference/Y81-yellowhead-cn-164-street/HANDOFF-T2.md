# Y81 CN over Yellowhead at 164 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y81.py`, a configuration for `tools/interchange.py`. Model `br_y81_yellowhead_cn_164_street`, placed at 53.576, -113.6044 with datum 673.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 79067-1 (B167, 1979), the CN Silton Industrial Lead over Yellowhead Trail: one track on a curved concrete deck with four spans of 18.1, 29.9, 25.6 and 14.7 m, south to north. The rail fill runs up to 120 m each way. Yellowhead Trail is left to the sim.

## Sourced

- **Plan:** OSM. The curve, deck edges and ends match the City 2019 aerial.
- **Span order:** the export lists the spans from 14.7 m. Only the reverse order puts a pier on Yellowhead's median barrier and both ends on the deck ends seen on the aerial.
- **Heights:** 2018 LiDAR (`elevation/y81-samples.json`). Track bed at about 680.7 m at the lowest pier, Yellowhead at about 672.8 m.
- **Width:** 6.2 m gross (Alberta).

## Assumed

- Concrete girders 1.8 m deep. The export's span type is CC and no drawing was found, so the real deck may be a box.
- Single round columns with hammerhead caps, square ends, handrails.
- No clearance is published. The model clears the road by about 6.1 m.

## To check in the sim

1. The sim's own track against the modelled track bed at both ends.
2. The columns against Yellowhead's lanes.
