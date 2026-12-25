# R322 CN bridge west of Scotford: model handoff

Modelled 2026-12-24 by `scenery-edmonton-bridges/tools/site_r322.py`, model `br_r322_cn_scotford` (one chunk, 28,756 vertices, last LOD 948). Datum 596.60 m, the 2018 water surface. Not seen in the sim.

What is measured, scaled and assumed is in `NOTES.md` and the module docstring.

## Checks

- Rail against the 2018 DSM along the deck: median 0.02 m, 90 % within 0.06 m.
- River piers against LiDAR returns beside the deck: 0.0, 1.4 and 0.4 m.
- Plan over Esri imagery: joints, piers, wingwalls and refuges line up.
- Rendered through the two solved photo cameras: spans, girder depth and piers match.
- No visible coplanar faces.

## Assumed

Girder spacing (4.7 m), cross frames and bracing, stiffener positions, ballast depth, railing post spacing (2.4 m), pier footings, abutment seats.

## To check in the sim

1. Whether the sim's track meets the model's at the wingwall ends (rail 620.45 m east, 621.25 m west). The model's track stops 1 m past them.
2. Whether the flattened river polygon leaves a step at the banks. The plinths go 4 m below the datum.
3. The girder colour. It uses the package's weathering-steel swatch (`RUST`), which is redder than the photographs.
