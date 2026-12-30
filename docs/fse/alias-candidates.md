# FSEconomy alias candidates

For a later session. Not made yet, checked on paper only (2026-12-30). The [first 24](../../aircraft-fse-aliases/README.md) are done.

## How to add one

1. Add a line to `ALIASES` (and to `PLANES`, for a new stock plane) in `aircraft-fse-aliases/tools/gen_aliases.py`. It takes tanks, speed and burn from `aircraft-configs.xml` and refuses a title that isn't an alias of exactly that model.
2. Start the VFS projection in the sim's DevMode, run the generator, close the sim, and run `build.bat fse-aliases`.
3. Load any flight and check the title and the tanks with `aircraft-fse-aliases/tools/check_aliases.py`.

The rules: same tank layout as the stock plane, cruise within about 15%, same number of engines, and full FSE fuel plus a 190 lb pilot within the stock maximum weight.

"Payload" is what's left, in pounds, after the pilot and full fuel. "Fuel flow" is the multiplier needed to reach FSE's range, worked out from the burn rate shown on the plane's selection screen, so treat it as a first guess. "Measure" means that rate was missing or unreliable.

## Candidates

| FSE model | Fly it on | Tanks, now → FSE | Cruise, FSE / sim | Payload | Fuel flow |
|---|---|---|---|---|---|
| Beechcraft Bonanza F33 | Bonanza G36 | 40/40 → 40 / 40 | 160 / 176 | 380 | about 0.79 |
| Beechcraft Debonair | Bonanza G36 | 40/40 → 37 / 37 | 161 / 176 | 416 | about 0.79 |
| Bellanca 260 | Bonanza G36 | 40/40 → 29 / 29 | 176 / 176 | 512 | about 0.72 |
| Piper PA-32 Saratoga TC | Bonanza G36 | 40/40 → 53 / 53 | 170 / 176 | 224 | leave |
| Commander 115 | Bonanza G36 | 40/40 → 45 / 45 | 190 / 176 | 320 | leave |
| Van's RV-10 | Bonanza G36 | 40/40 → 30 / 30 | 160 / 176 | 500 | leave |
| Howard DGA-15 | Bonanza G36 | 40/40 → 41 / 41 | 170 / 176 | 368 | leave |
| Socata TB21GT Trinidad | Bonanza G36 | 40/40 → 44 / 44 | 148 / 176 | 332 | leave |
| Socata TB-10 Tobago | PA-28-236 Dakota | 36/36 → 27 / 27 | 127 / 142 | 676 | about 0.69 |
| Grumman Tiger | PA-28-236 Dakota | 36/36 → 26 / 26 | 140 / 142 | 688 | about 0.63 |
| Piper PA-24 Comanche | PA-28-236 Dakota | 36/36 → 45 / 45 | 140 / 142 | 460 | about 0.80 |
| Rockwell Commander 114 | PA-28-236 Dakota | 36/36 → 34 / 34 | 150 / 142 | 592 | about 0.80 |
| Commander 112 | PA-28-236 Dakota | 36/36 → 24 / 24 | 143 / 142 | 712 | about 0.67 |
| SIAI-Marchetti S.205 18/R | PA-28-236 Dakota | 36/36 → 27 / 27 | 143 / 142 | 676 | about 0.61 |
| Cessna 177RG Cardinal | PA-28-236 Dakota | 36/36 → 31 / 31 | 130 / 142 | 628 | about 0.74 |
| Cessna 207 Stationair 8 | C185F Skywagon | 32.5/32.5 → 40 / 40 | 144 / 147 | 1080 | leave |
| Found Bush Hawk | C185F Skywagon | 32.5/32.5 → 50 / 50 | 145 / 147 | 960 | about 0.50 |
| Helio Super Courier H-295/U-10b | C185F Skywagon | 32.5/32.5 → 60 / 60 | 130 / 147 | 840 | leave |
| Dornier Do-27 A4 | C185F Skywagon | 32.5/32.5 → 48 / 48 | 125 / 147 | 984 | leave |
| Stinson Reliant | C172SP G1000 | 28/28 + 1.6 reservoir → 41 / 41 | 124 / 124 | 309 | leave |
| Gippsland GA8 Airvan | C172SP G1000 | 28/28 + 1.6 reservoir → 44 / 44 | 120 / 124 | 273 | leave |
| American Champion Scout | XCub | 23/23 → 18 / 18 | 112 / 126 | 506 | leave |
| Piper PA-22 Tri-Pacer | XCub | 23/23 → 18 / 18 | 117 / 126 | 506 | leave |
| Globe Swift | XCub | 23/23 → 25 / 25 | 120 / 126 | 422 | leave |
| Cessna 140 | Cessna 152 | 13/13 → 13 / 13 | 100 / 107 | 248 | leave |
| Zenair CH 801 | Cessna 152 | 13/13 → 15 / 15 | 106 / 107 | 224 | leave |
| Luscombe Phantom 145 | Cessna 152 | 13/13 → 16 / 16 | 116 / 107 | 212 | leave |
| Kitfox Series 5 STi | Savage Cub | 9/9 → 13 / 13 | 92 / 91 | 239 | measure |
| Liberty XL2 | VL-3 | 11.6/11.6 → 14 / 14 | 120 / 130 | 45 | measure |
| Columbia 400 | C400 Corvalis TT | 53/53 → 49 / 49 | 230 / 235 | 322 | about 0.74 |
| Lancair Legacy | C400 Corvalis TT | 53/53 → 33 / 33 | 240 / 235 | 514 | about 0.49 |
| Pilatus PC-24 | Citation CJ4 | 435/435 → 445 / 445 | 430 / 451 | 1097 | leave |
| Raytheon Premier1 | Citation CJ4 | 435/435 → 275 / 275 | 400 / 451 | 3375 | leave |
| Cessna Citation XLS+ | Citation CJ4 | 435/435 → 506 / 506 | 472 / 451 | 280 | leave |
| Epic Aircraft Epic E1000-G (Aerobask) | TBM 930 | 150.5/150.5 → 145 / 145 | 310 / 330 | 728 | leave |
| Lancair Evolution | TBM 930 | 150.5/150.5 → 84 / 84 | 290 / 330 | 1545 | leave |
| Beechcraft Starship 2000A | King Air 350i | 79.5/190/190/79.5 → 88 / 194 / 194 / 88 | 315 / 300 | 2576 | leave |
| Eurocopter AS-350 Ecureuil | H125 | 160 → 143 | 131 / 140 | 1487 | measure |
| Eurocopter Colibri EC 120 | H125 | 160 → 121 | 125 / 140 | 1634 | measure |
| Airbus Helicopters H130 (EC130 B4 XP) | H125 | 160 → 139 | 120 / 140 | 1514 | measure |
| Bell 206L Long Ranger | R66 | 75 → 119 | 115 / 110 | 283 | leave |
| Bell 205A-1/UH-1C | R66 | 75 → 91 | 105 / 110 | 470 | leave |
| Beriev BE-103 | G-21 Goose | 110/110 → 68 / 68 | 135 / 140 | 1374 | measure |
| Lockheed L10A Electra | G-21 Goose | 110/110 → 140 / 140 | 161 / 140 | 510 | measure |
| Tecnam P2012 Traveller | G-21 Goose | 110/110 → 99 / 99 | 165 / 140 | 1002 | measure |
| Cessna 337 Skymaster | G-21 Goose | 110/110 → 75 / 75 | 140 / 140 | 1290 | measure |
| Cessna T303 Crusader | G-21 Goose | 110/110 → 71 / 71 | 165 / 140 | 1338 | measure |
| Piper PA-44 Seminole | G-21 Goose | 110/110 → 54 / 54 | 155 / 140 | 1542 | measure |
| Beechcraft Duchess 76 | G-21 Goose | 110/110 → 52 / 52 | 154 / 140 | 1566 | measure |
| DeHavilland DH104 Dove | G-21 Goose | 110/110 → 101 / 101 | 174 / 140 | 978 | measure |
| Cessna 206 Stationair | T206H (Community) | 46/46 → 44 / 44 | 150 / 155 | 706 | measure |
| Cessna 207 Stationair 8 | T206H (Community) | 46/46 → 40 / 40 | 144 / 155 | 754 | measure |
| Gippsland GA8 Airvan | T206H (Community) | 46/46 → 44 / 44 | 120 / 155 | 706 | measure |
| ATR 42-500 | Dash 8 Q400 (Community) | 886/886 → 758 / 758 | 300 / 360 | 20103 | measure |
| Saab 2000 | Dash 8 Q400 (Community) | 886/886 → 442 / 442 | 370 / 360 | 24337 | measure |
| Fokker 50 | Fokker F27-500 (Community) | 669/669 + 13/13 collectors → 678 / 678 | 285 / 250 | 9225 | measure |
| Hawker Siddeley HS-748 | Fokker F27-500 (Community) | 669/669 + 13/13 collectors → 865 / 865 | 244 / 250 | 6719 | measure |
| NAMC YS-11 | Fokker F27-500 (Community) | 669/669 + 13/13 collectors → 662 / 662 | 236 / 250 | 9439 | measure |
| Convair 580 | Fokker F27-500 (Community) | 669/669 + 13/13 collectors → 863 / 863 | 282 / 250 | 6746 | measure |
| ATR 72-500 | Fokker F27-500 (Community) | 669/669 + 13/13 collectors → 841 / 841 | 250 / 250 | 7041 | measure |
| Antonov An-24 | Fokker F27-500 (Community) | 669/669 + 13/13 collectors → 733 / 733 | 260 / 250 | 8488 | measure |
| DeHavilland Dash 8 Q300 | Fokker F27-500 (Community) | 669/669 + 13/13 collectors → 420 / 420 | 285 / 250 | 12682 | measure |
| Cessna 408 SkyCourier | Fokker F27-500 (Community) | 669/669 + 13/13 collectors → 360 / 360 | 210 / 250 | 13486 | measure |
| Curtiss C46 | DHC-4 Caribou (Community) | 414/414 → 703 / 703 | 150 / 160 | 1614 | measure |
| Fairchild C123 | DHC-4 Caribou (Community) | 414/414 → 722 / 722 | 180 / 160 | 1386 | measure |

Best next: the Stationair, Cessna 207, Columbia 400, TBM 930 (146/146), AS-350, PC-24, Starship and C-46. They are close in type as well as in numbers. The DHC-4, F27, Q400 and T206H are Community add-ons, so aliases on those need their own package: a missing plane shouldn't be a dependency of the stock set.

## Exact versions of the near matches

[The audit](audit.md#near-matches) lists planes FSE already recognizes with tanks a few gallons off. A preset with the exact sizes is quick to make: C172 (27/27), Dakota (39/39), DA62 (18/26/26/18), CJ4 (430/430), Vision Jet (147/147), R66 (73, moved to the centreline), Caravan (166/166), 737-800 (1288/4299/1288).

## Needs a layout change, so skip

- Pilatus PC-6: FSE wants four tanks, the plane has two.
- Nomad, Turbo Mallard and H160 on the Twin Otter: its tanks are fore and aft, theirs are left and right.
- Cheyenne II and IIXL on the King Air: FSE has tip tanks where the King Air has aux tanks.
- Lodestar, Mallard, Albatross, Cessna 310, Aztec and Navajo on the DC-3: its second pair is centre tanks, theirs are aux.
- Baron, Cessna 414 and other piston twins: the basic edition has no suitable twin. The Goose is the only one with two wing tanks.
