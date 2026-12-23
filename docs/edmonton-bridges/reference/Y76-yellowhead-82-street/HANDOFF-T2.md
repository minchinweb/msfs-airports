# Y76 Yellowhead / 82 Street: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y76.py`, a configuration for `tools/trench_slab.py`, which it shares with Y75. Model `br_y76_yellowhead_82_street`, placed at 53.5822, -113.4673 with datum 657.50 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta structure 41170 (1988): a single-point interchange on one wide slab over Yellowhead Trail, which runs in a walled trench. The slab is at street level and its east and west edges are curved. The trench walls and median barrier run 40 m past the slab each way. The streets, ramps and Yellowhead's surface are left to the sim.

## Sourced

- **Plan:** City 2019 aerial, for the walls and curved edges. The walls are 31 m apart between faces; Alberta lists a 34.2 m span.
- **Heights:** 2018 LiDAR. Slab and streets at about 665.2 m, Yellowhead at about 658.0 m.
- **Clearance:** about 5.3 m in the model, 5.2 m published.
- **Flat soffit, no centre pier, wall pilasters, median barrier:** Mapillary photos in `street/`, looked at only.

## Assumed

- Slab 2.0 m deep, worked back from the clearance.
- Pilasters 0.8 m wide, about 5 m apart. Parapets 0.8 m high.
- Six plain dashed lane lines on 82 Street. Left out: yellow centre lines, traffic islands, turn markings, signals, and the block pattern on the walls.

## To check in the sim

1. **Whether the sim's terrain has the trench**, as for Y75. If it is flat there, the walls are buried and only the slab and parapets show.
2. The slab's 8 cm step above the street.
