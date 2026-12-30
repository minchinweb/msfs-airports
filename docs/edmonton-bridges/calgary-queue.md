# Calgary area bridges: work queue

Asked for by William, 2026-12-28. Do them in this order. They all go to the `calgary` package (within 85 km of CYYC).

1. **Ring road** (Stoney Trail and Tsuut'ina Trail, Highway 201). Modelled 2026-12-28 (Z780 to Z897), not yet built or seen in the sim.
2. **Highway 2** (Deerfoot Trail) through the city, and on to about 85 km from CYYC. Modelled 2026-12-28 (Z898 to Z973), not yet built or seen in the sim. The stretch north of Stoney Trail was already built (Z758 to Z773, Z776).
3. **Trans-Canada** (Highway 1, 16 Avenue in the city) to about 85 km east and west of CYYC. Modelled 2026-12-28 (Z974 to Z1017), not yet built or seen in the sim.

Rules, as for `plain-bridges.md`: road and rail bridges 20 m or longer, footbridges 40 m or longer, within 350 m of the highway. Leave out what is proposed or under construction. The next free number is 1055.

4. **River bridges** in Calgary city limits: every road, rail and foot bridge over the Bow and the Elbow not already built by 1 to 3. The landmarks (Peace Bridge, Centre Street, Reconciliation, Louise, 10 Street, George C. King) are not built: the sim's photogrammetry already has them (table in [plain-bridges.md](plain-bridges.md)). Modelled 2026-12-28 (Z1018 to Z1054), apart from the landmarks; not yet built or seen in the sim.
   Not within 350 m of Highway 2, so still to do here: Glenmore Trail SE and 17 Avenue SE over the Bow. Already built with Highway 2: Z923, Z933 to Z935, Z938, Z951, Z960. Built with the Trans-Canada: Z992, Z993, Z1008.

5. **Freeway surface, a later project** (William, 2026-12-28). The sim's aerial imagery is older than the west leg of the ring road (2023) and the new Deerfoot ramps at Anderson Road: it shows fields or construction there, although its traffic already drives the new routes. Until the road itself is drawn, the bridges with no road in the sim are hidden: kept in `plain_bridges.json`, but not placed.
   - Hidden sites: Z780, Z814, Z816, Z817, Z818, Z819, Z821, Z822, Z833, Z834, Z836, Z837, Z897, Z946, Z947, Z950, Z984, Z985, Z1042.
   - Hidden decks, with the older bridge beside them kept: Z788 (way 82586569, way 1286858210); Z796 (way 538909576, way 1301919641); Z806 (way 969617962); Z815 (way 748450377, way 1230206357); Z942 (way 502848920); Z949 (way 37353778); Z951 (way 10012570, way 1483591958).
   - To show one again, delete its `hidden` entry (on the record or the deck), run `gen_bridges.py` for it and rebuild `calgary`.
   - The southwest and south legs (2020 to 2021) are in the sim; their bridges were photographed on 2026-12-28 and fit.

## Crowchild Trail interchange at the Bow: the ramps stay the sim's own (William, 2026-12-29)

Z1021 has both Crowchild Trail decks. **Do not build the rest:** the ramps at both ends and Crowchild Trail over Memorial Drive are already in the sim's photogrammetry, raised and with lane markings (seen in the photos of 2026-12-29). OpenStreetMap ways: 4644254, 12100721, 1039236375, 1039236376 (south end), 209205303, 351702761, 12100718, 209205300, 37355109 (north end). The joins between our decks and the sim's roads were tidied the same day (approaches walled, clearing 0.5 m wide at both ends); built and right in the sim. Left as they are: a few pale scraps of the sim's old surface beside the south ramp, and the change of colour where the decks meet the sim's road.
