# M112 Highway 15 / 99 Avenue, Fort Saskatchewan — modeling brief

Three short concrete overpasses cross the Highway 15 cutting in Fort Saskatchewan, around 53.7022, -113.2270. Two carry 99 Avenue, a one-way pair. The third, 180 m north-west, is a 1957 road flyover that now carries a trail. Highway 15 runs north-west to south-east underneath, as a divided expressway. This is not R321, the Highway 15 river bridges 500 m to the north-west.

Written inline, without a research subagent. The sources are the Alberta export, the live OSM API and the 2018 LiDAR (see SOURCES.md). No photos were gathered. Unknowns are marked.

## Which deck is which

| Alberta | Built | Carries | OSM way | Notes |
|---|---|---|---|---|
| 77530-1 | 1974 | 99 Avenue north-eastbound, 2 lanes | 31881864 | South-east deck. Filed as "RAILWAY AVE HWY. 15 GRADE SEPARATION". Alberta point 1.5 m off the way. |
| 77530-2 | 1997 | 99 Avenue south-westbound, 2 lanes | 31882207 | North-west deck. Alberta point 0.1 m off the way. |
| 74540-1 | 1957 | Trail (cycleway 27239917) | 27239917 | "LOCAL ROAD OVER HIGHWAY 15 FLYOVER". Alberta point 1.8 m off the way. |

- The two 99 Avenue centrelines are 14.7 m apart.
- A sidewalk (footway 1528841306) is mapped 4.8 m south-east of 77530-1, on its outer side. A cycleway (1341498934) is mapped about 5.7 m north-west of 77530-2, on its outer side.
- Alberta 74539-1, "PROVINCIAL HIGHWAY 15 OVER CNR", is a cancelled railway structure with no service year. It is not modelled.

## 77530-1 (1974)

- One span of 32 m, type FC. Nominal length 32 m; theoretical bridge length 45.1 m.
- Clear roadway 7.9 m; gross deck width 10.1 m. Skew 1°.
- Theoretical vertical clearance 5.3 m. No measured clearance is filed.
- Pile-founded abutments. Precast concrete deck, asphalt wearing surface.
- DECK_HEIGHT 6.7 m (datum not stated).

## 77530-2 (1997)

- One span of 34 m, type CBT. Nominal length 34 m; theoretical bridge length 45.1 m.
- Clear roadway 10 m. No gross width is filed. Skew 0°.
- Theoretical vertical clearance 5.2 m.
- Precast concrete deck with a silica-fume concrete wearing surface.
- DECK_HEIGHT 6.7 m (datum not stated).

## 74540-1 (1957)

- Three spans: 18.3, 24.4 and 18.3 m, type PO. Nominal length 61 m.
- Clear roadway 4.9 m; gross deck width 6.1 m.
- Vertical clearance 5.4 m theoretical, 5.34 m measured.
- Precast concrete deck. DECK_HEIGHT 7 m (datum not stated).
- Mapped way 63.3 m. Way 1325590565 (a path under construction) meets its north-east end.

## Deck heights (2018 LiDAR)

From the NRCan HRDEM 1 m clips (`elevation/`), read in `scenery-edmonton-bridges/tools/site_m112.py`:

- The 99 Avenue decks: about 627.6 m first-return. Each reads 12.5 to 13 m wide between its first-return edges, with 1 to 2 m between the two decks.
- Highway 15 under them: about 620.6 m.
- The trail deck: about 626.5 m (626.4 to 626.8 along it), about 7 m wide over the railings.

## Approaches

No grades are published. The OSM approach ways in `geometry.json` are plan geometry only, followed 400 m from each deck end and clipped there. The LiDAR samples in `elevation/m112-samples.json` give the ground along them.

## Still missing

- The FC, CBT and PO span-type codes are not defined in any source read here. Girder counts and depths are assumed in the model.
- Pier and abutment shapes for the trail bridge.
- Sidewalk widths on the 99 Avenue decks.
- Photos. None were gathered, and the City 2019 ortho is blank here (outside the city).
- Lamps and railings.
