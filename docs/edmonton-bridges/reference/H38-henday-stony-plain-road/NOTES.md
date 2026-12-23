# H38 Henday / Stony Plain Road: modeling brief

**Update 2026-12-23.** Written on the `bridges-refs` branch on 2026-11-09 and merged with Alberta's Structure-Export.csv (`geometry.json`, `alberta_structures`). The model is described in `HANDOFF-T2.md`.

Edmonton, west side. Anthony Henday Drive (Highway 216) crosses Stony Plain Road and 100 Avenue (both Highway 16A) at a combination interchange. Project centre 53.540, -113.659. Henday has three lanes each way on the mainline decks, one-way each. The 16A carriageways run under them. Wikipedia: exit 21; a $168 million interchange with seven bridges. Opening year is not stated in the sources checked. All six Alberta major bridges are year built 2011.

This is not H39 Henday / Yellowhead west (53.574, -113.662, Alberta file 85047, ten bridges). City Limits (VCCTY) sits between them. It is not H36 Henday / Whitemud west (53.512, -113.659) or H37 Henday / 87 Avenue (53.5228, -113.6592). Do not copy their spans or piers.

## Bridge

Alberta Transportation file 81038. Six major bridges, all NU (precast girder) single or two-span decks with concrete abutments and an ACP wearing surface; single-slope concrete barrier; no sidewalk. Inspected 24 January 2013.

| Id | Carries / over | Spans (m) | Girders | Clear roadway (m) | Roadway width (m) |
| --- | --- | --- | --- | --- | --- |
| N1-1 | Henday NB over 100 Ave (south) | 25.005, 43.008 (export) | not found | 26.0, skew 30 deg (export) | not found |
| S2-7 | Henday SB over 100 Ave (south) | 25.005, 46.009 | 10 | 23.7, skew 30 deg | 22.0 |
| N2-5 | Henday NB over Stony Plain Rd (north) | 49.13 | 9 | 18.3 | not stated |
| S1-6 | Henday SB over Stony Plain Rd (north) | 51.36 | 14 | 26.2 | 21.0 |
| NW-8 | North-to-west ramp over 100 Ave (east) | 34.813 | 4 | 9.9 | 8.8 |
| SE-9 | South-to-east ramp over Stony Plain Rd (west) | 39.127 | 4 | 9.2 | 9.0 |

S2-7 has three pier columns on 27 bearing piles; the others are single span with no pier. Wikipedia says seven bridges; Alberta's layer has six major bridges. The two short one-lane `bridge=yes` ways (OSM 153725859, 274090930) are the loop-ramp lanes on S1 and N1: the 2019 aerial shows one deck at each, with the lane marked off by chevrons. Alberta's export also lists NR1 and NR2 (81038-10, -11) as PROPOSED ramp structures; they are not built on the 2019 aerial.

OSM centrelines (plan only): N1 118.2 m, S2 121.6 m, N2 95.2 m, S1 97.3 m, NW 36.5 m, SE 79.5 m. They are longer than the inspection spans because they include abutment and approach. Not averaged.

Girder depth, deck thickness, and pier stations are not published. Posted vertical clearance on the inspections is 5.4 m (S1-6, N2-5, WB lane), 5.6 m (NW-8, EB), 5.5 m (SE-9, WB). These are clearances under the decks, not deck elevations.

## Approaches

Henday runs north-south. The two bridge pairs are about 330 m apart with an embankment between (DTM 695 m at the centre). OSM Henday ways: 122128551, 153725865, 174256542, 325101487, 847002323, 847002325, 847002346, 1289834153 (see `geometry.json`). Gradients are unpublished. Inspection remark: "Grade to N." at S2-7; settling approach at its south end (30 mm). Guardrail with FLEAT terminals, 11.3 to 57.0 m. Where each road meets grade is not published; LiDAR below gives levels.

## Deck

2018 LiDAR (CGVD2013, see `elevation/README.md`), DSM median along the centreline: N1 694.4 m, S2 694.7 m, N2 696.7 m, S1 696.7 m, NW 693.1 m, SE 695.8 m, link decks 696.4 m and 694.1 m. DTM under the decks 686 to 689 m, so rise 7.0 to 8.9 m (DSM minus DTM, not clear height). Deck is a little higher at the north pair than the south pair. No sidewalk, no crossfall or grade published.

## Street frames

Five Mapillary frames in `street/` (2018 to 2025). Dashcam; they show barriers, lamps, lanes and approaches, not the underside.

## Still missing

N1-1 inspection; girder depth; deck thickness; gradients; opening date; the purpose of the 3.5 m strip outside the west barrier on S1 and S2; open-licence photos; night lighting.
