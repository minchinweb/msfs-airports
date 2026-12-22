# Y84 Yellowhead / Santa Rosa: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y84.py`, a configuration for `tools/bridgelib.py`. Model `br_y84_yellowhead_santa_rosa`, placed at 53.57837, -113.449 with datum 652.00 m. The package builds (exit 0). **Not seen in the sim.**

The module draws its own geometry; it is not an `interchange.py` configuration.

## What is modelled

Alberta 77979-1 (B164, 1978): one skewed slab, about 45 m wide, that carries the rail corridor over Yellowhead Trail on two spans of 20.3 and 20.7 m. On it are the two Capital Line LRT tracks, the disused CN track and a paved service road. Three retaining walls run out from the slab corners. Yellowhead Trail and the tracks beyond the slab are left to the sim.

Alberta lists the road on the bridge as a local road. The aerial and OSM show the rail corridor at the recorded point, and no street crosses there.

## Sourced

- **Plan:** City 2019 aerial, measured on a grid along the tracks: slab edges, walls, service road, tracks. The ends are skewed as on the aerial.
- **Heights:** 2018 LiDAR. Track bed at about 659.9 m, Yellowhead at 652.0 to 652.7 m under the slab. The slab top is set at 660.05 m to stay clear of the terrain.
- **Spans, type (concrete slab), 5.3 m clearance:** Alberta export.

## Assumed

- Slab 2.1 m deep, ballast included. That gives the published clearance.
- One solid pier in Yellowhead's median. The export says concrete piers, with no shape.
- 0.9 m parapets, wall thickness, and how far the walls run (about 40 m on the south side, 23 m on the north-west).
- The LRT's overhead wires and masts, and the short stub track on the east side, are left out.

## To check in the sim

1. Whether the sim's terrain has the cutting for Yellowhead. If it is filled in at track level, the slab shows but the road does not pass under it. The same question is open for Y70 to Y72.
2. The sim's own tracks and trains against the slab top.
