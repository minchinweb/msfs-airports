# H37 and T132: model handoff

Modelled 2026-12-21 by `scenery-edmonton-bridges/tools/site_h37.py`, model `br_h37_henday_87_avenue`. Datum 688.00 m. `python -I site_h37.py --check` prints the levels and clearances.

## Sourced

Plan, deck edges, deck level, span lengths, skew and median pier for the road bridge; position rules and clearances for T132. See NOTES.md.

- Modelled road deck against the 2018 first returns: median 0.07 m low, 32 samples (one is 1.08 m off, a vehicle).
- Least clearance: road bridge 5.71 m, LRT bridge 6.14 m.

## Assumed

- The shorter span is the west one, which puts the pier on the Henday's median.
- Road bridge: ten girders 2.2 m deep, six round pier columns, barrier and railing shapes.
- **T132:** five concrete girders 2.0 m deep, deck 11.8 m wide, level 0.35 m above the road deck, three pier columns, catenary poles.
- **T132 position:** the OSM tracks leave 7.8 m between the decks. The model's line is 2.3 m further south, which gives 10.1 to 11.9 m.
- **T132 approaches:** walled fill falling at 4 %. The west fill ends at the edge of the LiDAR clip, 1 m up, where the real track carries on to Lewis Farms.
- The 87 Avenue approaches are redrawn for up to 150 m each side and sink into the ground at the ends.

The ramps, the other 85007 structures and the at-grade LRT track are not modelled.

## To check in the sim

1. The approach roads against the sim's own 87 Avenue: overlap, and how they fade out.
2. The LRT fill where it crosses near the west ramps.
3. The Henday's lanes against the pier and abutments.
