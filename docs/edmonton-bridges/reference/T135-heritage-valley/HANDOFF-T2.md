# T135 Anthony Henday Drive LRT bridge: model handoff

Modelled 2026-12-21 by `scenery-edmonton-bridges/tools/site_t135.py`, model `br_t135_henday_lrt` (one chunk). Datum 680.00 m. The bridge is under construction; this is the finished structure. NOTES.md was written on 2026-11-23, when edmonton.ca was down. The facts below replace its "not published" lines where they differ.

## Sourced

- **Agreement** (Schedule 5 Part 4, 4-1.5 and 4-3.2.1): two steel network arch spans with a post-tensioned concrete deck over the Henday, a precast-girder span at each end, inclined hangers, 49 degree skew, a chamfered rectangular hammerhead pier in the median, two-column or hammerhead piers at the outer ends of the arches, direct-fixation track, at least 6.2 m over the mainline and ramps.
- **Plan:** OSM way 1287491491, now tagged as a bridge, 201.6 m. Track ways 1287491490 and 1287491492 on either side.
- **Form:** the City's renderings (2024 booklet page 22, spring 2026 booklet page 26). White vertical ribs, cross struts, crossed hangers, railings outside the ribs, round columns under the outer caps.
- **Ground:** 2018 LiDAR.

## Assumed

The agreement's preliminary drawings (Appendix 4-1.5A) are only a cover page in the published PDF, so no dimension comes from a drawing.

- **Spans 24.8, 72, 72 and 32.8 m.** The median pier is centred between the carriageways and the outer piers stand clear of both ramps. Equal arches are assumed.
- **Arch rise 15 m,** scaled from the train in the 2026 rendering.
- **Levels.** Crest of the deck 692.85 m, set by the clearance. Least clearances in the model: 6.7 m (south ramp), 6.6 m (eastbound), 6.4 m (westbound), 6.4 m (north ramp).
- Deck 13.6 m wide and 1.5 m deep; ribs 11.2 m apart; 12 hangers each way per rib; seven struts; all member sizes.
- Track centres 4.3 m, centre catenary poles every 36 m.
- Embankments: 4.5 % grades, 3:1 slopes, from 182 m south-west of the bridge to 170 m north-east of it. The agreement bars fill from the pipeline right-of-way east of the track, so the real north approach may use walls.

The at-grade track beyond the embankments (K203, K204) is not modelled.

## To check in the sim

1. The ends of the embankments: the track stops there, 0.4 m above the 2018 ground.
2. The overhead lines north of the Henday, if the sim draws them: the track passes under them.
3. The clearance over the sim's own Henday surface and traffic.
4. Against photographs once the arches are up: rise, span split, bracing and colour.
