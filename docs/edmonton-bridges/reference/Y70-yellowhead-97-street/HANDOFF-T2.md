# Y70 Yellowhead / 97 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y70.py`, a configuration for `tools/trench_slab.py`, which it shares with Y71. Model `br_y70_yellowhead_97_street`, placed at 53.5814, -113.4921 with datum 660.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 79365-1 (1982): a single-point interchange on one wide slab over Yellowhead Trail, which runs in a walled trench. The slab is at street level and its east and west edges are curved. The trench walls and median barrier run 45 m past the slab each way. The streets, ramps and Yellowhead's surface are left to the sim.

## Sourced

- **Span and width:** Alberta export, one 27.9 m span and 64 m gross width. In the model the slab is 52 m wide at mid-span and 77 m at the walls.
- **Plan:** City 2019 aerial, for the walls and curved edges. The model is within about 0.8 m of the points read from it.
- **Heights:** 2018 LiDAR. Slab and streets at about 667.0 m, Yellowhead at about 660.7 m.
- **Flat soffit, no centre pier, wall pilasters, median barrier:** Mapillary photo in `street/`, looked at only.

## Assumed

- Slab 1.0 m deep, which leaves about 5.4 m over Yellowhead. Alberta publishes no clearance.
- Pilasters 0.8 m wide, about 5 m apart. Parapets 0.8 m high.
- Seven plain dashed lane lines on 97 Street. Left out: yellow centre lines, traffic islands, turn markings, signals and sign gantries.

## To check in the sim

1. **Whether the sim's terrain has the trench.** If it is flat there, the walls are buried and only the slab and parapets show, with Yellowhead crossing at street level.
2. The slab's 8 cm step above the street.

The City's Yellowhead work west of here is due to finish in 2027 and may change this interchange.
