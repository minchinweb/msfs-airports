# Y77 Yellowhead / Wayne Gretzky Drive: Tier 2 handoff

Modelled 2026-12-21: `scenery-edmonton-bridges/tools/site_y77.py`, a configuration for `tools/trench_slab.py`, which it shares with Y75 and Y76. Model `br_y77_yellowhead_gretzky`, placed at 53.5806, -113.4530 with datum 654.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 82246-1 (1995), "Wayne Gretzky Drive over Yellowhead Trail", also named Fort Road - YHT grade separation (B272). It is a single-point interchange on one wide slab over Yellowhead Trail, which runs in a walled trench. The trench walls and median barrier run 40 m past the slab each way. The streets, ramps and Yellowhead's surface are left to the sim.

## Sourced

- **Span:** Alberta export, one 35.5 m span, precast concrete deck. No deck width or clearance is published.
- **Plan:** City 2019 aerial, for the walls (32.4 m between faces) and curved edges. The model's outline follows both when laid over it.
- **Heights:** 2018 LiDAR. Slab 662.5 m in the middle and 662.2 m near its ends, Yellowhead 654.5 to 655.5 m under it.

## Assumed

- Slab 2.0 m deep, as at Y76, which leaves about 5.0 to 6.0 m over Yellowhead.
- Flat soffit, wall pilasters and median barrier as at Y76. No photo from under this deck was checked.
- The slab is level at 662.5 m, so it stands about 0.3 m above the street at its four corners.
- Seven plain dashed lane lines. Left out: traffic islands, turn markings and signals.

## Nearby, modelled separately

- Santa Rosa over Yellowhead (Alberta 77979-1, 1978, two spans), about 350 m south-east: Y78.
- Wayne Gretzky Drive over the CN and LRT tracks (Alberta 81772-1 and -2, 1995, one 51.4 m span each), about 600 m south: C123.

## To check in the sim

1. **Whether the sim's terrain has the trench**, as for Y75 and Y76.
2. The step at the slab's corners.
