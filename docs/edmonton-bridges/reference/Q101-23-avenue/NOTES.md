# Q101 Calgary Trail / 23 Avenue: modeling brief

23 Avenue over Calgary Trail and Gateway Boulevard and over the CN railway beside them: a bridge for each direction over the road, and another for each over the tracks. Modelled 2026-12-26, see `HANDOFF-T2.md`. Street-level photos are in `street/`.

## Alberta records

| Structure | Description | In service | Type | Spans (m) | Skew (deg) | Clear roadway (m) | Deck width (m) | Measured clearance (m) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 85249-1 | 23 AVE OVER HWY 2 EDMONTON | 2010 | WG | 22.7, 26.1 |  |  | 22.6 |  |
| 85249-2 | 23 AVE OVER HWY 2 EDMONTON | 2009 | WG | 23.7, 22.7 |  |  | 22.6 |  |
| 85249-3 | 23 AVE OVER CNR EDMONTON | 2010 | WG | 22.5 |  |  | 22.6 |  |
| 85249-4 | 23 AVE OVER CNR EDMONTON | 2009 | WG | 22.5 |  |  | 28.3 |  |

WG: welded steel girders. TH: through truss. The other codes are precast or cast concrete types. Empty cells are not published.

## Ramps (2026-12-29)

The ramps on both sides of 23 Avenue stand on banks between retaining walls, up to 9 m high. The bare-earth LiDAR leaves most of them out, and so does the sim's ground. Drawn with `walled_bank.py` from the 2018 first returns and the 2019 aerial:

- **Gateway Boulevard (northbound):** up from the south and down to the north, level between the two bridges. In Q101.
- **Calgary Trail (southbound), north of 23 Avenue:** the exit up to 23 Avenue. In Q101. At 23 Avenue itself the ground is already high.
- **Calgary Trail (southbound), south of 23 Avenue:** one bank carries the road back down to Calgary Trail and the road up to the 19 Avenue flyover, then they part. In Q396.

Assumed: plain concrete walls, 0.85 m parapets, lane lines about 3.6 m apart.
