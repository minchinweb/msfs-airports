# Long railway trestles in Alberta

Fifteen large trestles, built 2026-12-29 as Z1055 to Z1069 at William's request. The list came from OpenStreetMap (railway bridges of 140 m or more). Already built before that: Rochfort Bridge (Z496), Magnolia (Z501), Entwistle (Z503), Sangudo (Z490), Wabamun (Z461, Z462), the Camrose group (Z434 to Z439), Gwynne (Z440, Z441) and Bigstone Creek (Z447) near Wetaskiwin, the High Level (R306), Clover Bar (R318), Red Deer (Z745), Rocky Mountain House (R293).

## Deliberately not modelled: the Lethbridge Viaduct

The sim already has it (49.6982, -112.8535; 1,624 m). Seen in MSFS 2024 on 2026-12-29: steel towers, a deck with a red top. William decided to leave it to the sim. Do not add one.

## The table

One builder, `scenery-alberta-vfr/tools/bridges/trestles.py`, draws them all from `trestles.json`. Do not edit the JSON by hand: change the span table in [tools/trestles/tdata.py](tools/trestles/tdata.py) and run it.

| Code | Trestle | Length | Height | Towers | Level | Package |
|---|---|---:|---:|---:|---|---|
| Z1055 | Fabyan Trestle over the Battle River | 836 m | 48 m | 26 | sim | alberta |
| Z1056 | Mintlaw Trestle over the Red Deer River | 619 m | 38 m | 14 | LiDAR | red-deer |
| Z1057 | Monarch Trestle over the Oldman River | 575 m | 40 m | 17 | sim | lethbridge |
| Z1058 | Beaver River Trestle, Iron Horse Trail | 447 m | 33 m |  | sim | alberta |
| Z1059 | Carmangay Trestle over the Little Bow River | 306 m | 41 m | 8 | LiDAR | lethbridge |
| Z1060 | Wapiti River railway bridge | 758 m | 59 m | 15 | LiDAR | grande-prairie |
| Z1061 | Meikle River trestle, Manning Subdivision | 642 m | 51 m | 19 | sim | alberta |
| Z1062 | Peace River railway bridge | 518 m | 23 m |  | LiDAR | alberta |
| Z1063 | Smoky River railway bridge, Grande Cache | 501 m | 36 m | 7 | LiDAR | grande-prairie |
| Z1064 | Smoky River railway bridge, north of Grande Cache | 469 m | 59 m | 8 | LiDAR | grande-prairie |
| Z1065 | Ardley Trestle over the Red Deer River | 456 m | 47 m | 5 | LiDAR | red-deer |
| Z1066 | Little Smoky River trestle | 299 m | 30 m | 2 | LiDAR | alberta |
| Z1067 | Maskuta Creek (Prairie Creek) trestle | 240 m | 30 m | 6 | LiDAR | alberta |
| Z1068 | Taunton Trestle | 172 m | 27 m |  | sim | alberta |
| Z1069 | Heart River trestle, Peace River | 184 m | 43 m | 5 | LiDAR | alberta |

"Level" says where the height of the track comes from: **LiDAR** (the surface model's top of rail, 1 m grid), or **sim** (no LiDAR there: the sim's ground 30 to 60 m behind each end).

## Where the facts come from

- **Line:** OSM, moved sideways to the deck the LiDAR shows, or to the aerial (World Imagery) where there is no LiDAR. The two agree to about 1 m where both exist.
- **Towers and spans:** read from the aerial strips, where the tower feet or their shadows show. Good to about 2 m.
- **Published figures that match:** Fabyan 26 towers and 846 m; Mintlaw two 150 ft trusses with 75 ft and 45 ft spans; Monarch 576 m; Maskuta six 50 ft and seven 70 ft spans; Heart River eleven 45 ft spans and a 115 ft deck truss; Peace River six 200 ft deck trusses, one 200 ft through truss and four girders. All from forthjunction.ca, Wikipedia and mdwainwright.ca.
- **Ground under the towers:** the lower of the sim's ground and the LiDAR.
- **Colours:** Wapiti and both Smoky River bridges are orange-red in the aerial. The others are drawn dark, as they look in the aerial.

**Seen in the sim, 2026-12-29:** all fifteen stand on the ground, and their tracks meet the sim's.

## Assumed

- Every member size, girder depth and truss height, and the number of panels.
- The spacing of timber bents (4.6 m).
- The kind of span over the river at Fabyan and Manning (deck trusses). The spans are too long for the plain girders beside them.
- Taunton: a timber trestle from end to end. Trees hide it in the aerial, and sources give it 173 m (OSM) or 220 m.
- Little Smoky: steel girders over the river. The aerial shows a thin deck.
- The two end spans at Peace River, and the outer ends at Ardley.
- The Grande Cache bridge (Z1063): about 25 m of its west end is under the hillside, which the sim has 4 m higher than the LiDAR.
- Abandoned bridges (Mintlaw, Little Smoky) have no rails and no banks: Mintlaw's ends were cut off on purpose.
