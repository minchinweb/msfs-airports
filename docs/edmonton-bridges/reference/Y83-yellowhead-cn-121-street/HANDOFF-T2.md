# Y83 CN over Yellowhead at 121 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y83.py`, a configuration for `tools/interchange.py`. Model `br_y83_yellowhead_cn_121_street`, placed at 53.5807, -113.5306 with datum 665.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Two CN bridges over Yellowhead Trail, about 25 m apart at mid-span:

| Deck | Alberta | Spans, south to north | Width |
| --- | --- | --- | --- |
| West | 79069-2 (1979) | 13.5, 18.1, 18.1, 13.6 m | 11.9 m, one track on the east half |
| East | 79069-1 (B172, 1980) | 15.3, 21.7, 21.7, 22.6 m | 6.9 m, one curved track |

The rail fill runs up to 120 m each way. Yellowhead Trail is left to the sim.

## Sourced

- **Plan:** OSM. Deck edges, the ends of the west deck and both median piers were checked on the City 2019 aerial.
- **Span order (east):** reversed from the export, so that a pier stands on Yellowhead's median.
- **Heights and widths:** 2018 LiDAR (`elevation/y83-samples.json`). Track beds at about 672.0 m, Yellowhead at about 664.3 m. No width is published.

## Assumed

- Concrete girders 1.4 m (west) and 1.6 m (east) deep; the export's span types are CB and CC.
- Three round columns per pier on the west deck, single hammerhead columns on the east. Square ends, handrails.
- No clearance is published. The model clears the road by about 6.1 m.
- The west deck was built for two tracks. One is left on the aerial, so one is drawn.

Yellowhead Trail is being rebuilt here (127 Street to 118 Street). The model has the bridges as they stood in 2018 and 2019. The road's OSM lines already follow the new works, so they do not match the lanes on the aerial.

## To check in the sim

1. The piers against the sim's Yellowhead lanes.
2. The sim's own tracks against the modelled track beds.
