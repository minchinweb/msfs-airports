# T131 87 Avenue guideway, P163 West Edmonton Mall, P164 Misericordia: model handoff

Modelled 2026-12-21 by `scenery-edmonton-bridges/tools/site_t131.py`, models `br_t131_87_avenue_1` to `_3`. Datum 670.00 m. The guideway is still being fitted out; this is the finished structure. `python -I site_t131.py --check` prints spans and clearances; `--sample` rereads the ground from the gitignored LiDAR clip.

NOTES.md dates from 2026-11-23, when edmonton.ca was down. Where the two differ, use this file. In particular, the guideway does not run "over the centre of the road" throughout: from S 700 to S 1,740 it stands on the north side of 87 Avenue.

## Sourced

- **Plan:** OSM construction ways 1194657487 and 1194657488 (tagged as a bridge, 1,993 m) and the at-grade ways at each end. Checked against the 2019 aerial.
- **Form:** one constant-depth precast segmental box girder under both tracks, in simple spans (Parsons), on 46 Y piers (Marigold). Spans are mostly 36 to 40 m (ReNew Canada). Photographs with that article show the inclined webs, wide wings, and the beam across the arms of each Y.
- **Clearance:** at least 5.5 m over the streets and the mall and hospital entrances (project agreement, Schedule 5 Part 4, 4-3.1.1.2).
- **Stations:** side platforms 104 m and 108 m long (OSM). Five spans on box beams 1.4 m deep (Spannovation). Round columns, white fascia, curved glazed shell on white ribs, timber soffit, glazed hall and stair screen (City renderings).
- **Ground:** 2018 LiDAR, `elevation/t131-samples.json`.

## Assumed

- **Girder** 2.4 m deep, 10.4 m wide. Track centres 4.7 m come from OSM.
- **Rail level:** girder soffit 5.9 m above the smoothed ground, platforms level, approaches at 4.5 %. The deck is 676.1 to 685.9 m. Least street clearance is 5.68 m.
- **Pier stations:** 45 Y piers, placed clear of the streets and the entrances seen on the 2019 aerial, spans up to 42.5 m. Six two-column bents carry each station. The real count is 46.
- **Ends:** abutments 3.4 m high where the OSM bridge ways end, then walled fill to the ground.
- **Stations:** platform width 5 m, shell, hall and screen sizes scaled by eye from the renderings. OSM draws the Misericordia platforms 11 m wide; that was not used. No lifts, signs or furniture.
- Catenary poles on the centreline, over the piers.

## To check in the sim

1. The ground-floor halls and piers against the sim's own mall transit centre, trees and road.
2. The sim's 87 Avenue still has its 2019 layout or older; piers may stand in lanes that were later moved.
3. The two ends of the track.
4. Draw distance of the three chunks along the mall.
