# FSEconomy aliases on stock planes

24 variants of stock MSFS 2024 planes that FSEconomy takes for something else. Each one is a preset that changes the title, the tank sizes and, where the range would be more than 20% short, the fuel flow. Weights, handling and looks stay the stock plane's.

| FSE model | Title | Flown on | Tanks, stock → FSE (gal) | Cruise, FSE / sim (kt) | Range, FSE / sim (nm) | Fuel flow |
|---|---|---|---|---|---|---|
| Cessna 210 Centurion | `Cessna 210` | Bonanza G36 | LMain=40->45 RMain=40->45 | 160 / 176 | 960 / 950 | 1 |
| Mooney M20 Juliet | `Mooney M20 Juliet` | Bonanza G36 | LMain=40->33 RMain=40->33 | 174 / 176 | 1044 / 1040 | 0.67 |
| Piper PA-32 Cherokee Six/ Saratoga | `Piper PA-32 Saratoga` | Bonanza G36 | LMain=40->49 RMain=40->49 | 160 / 176 | 1120 / 1035 | 1 |
| Cirrus SR22 G2 | `SR22 G2` | Bonanza G36 | LMain=40->46 RMain=40->46 | 180 / 176 | 1380 / 1388 | 0.7 |
| Cessna 162 Skycatcher | `Cessna 162 Skycatcher` | Cessna 152 | LMain=13->13 RMain=13->13 | 113 / 107 | 490 / 417 | 1 |
| Cessna 177 Cardinal | `Cessna 177 Cardinal` | Cessna 172SP G1000 | LMain=28->25 RMain=28->25 | 125 / 124 | 625 / 689 | 1 |
| Quest Kodiak | `Quest Kodiak` | Cessna 208B Grand Caravan | LMain=167.8->160 RMain=167.8->160 | 180 / 185 | 1280 / 1288 | 0.77 |
| Cessna Citation II | `Cessna Citation II` | Citation CJ4 | LMain=434.92->371 RMain=434.92->371 | 400 / 451 | 1855 / 1779 | 1 |
| Embraer Phenom 300 | `Embraer Phenom 300` | Citation CJ4 | LMain=434.92->403 RMain=434.92->403 | 420 / 451 | 1830 / 1933 | 1 |
| Piper PA-38 Tomahawk | `Piper Tomahawk` | Flight Design CTSL | LMain=17->15 RMain=17->15 | 124 / 120 | 744 / 982 | 1 |
| Diamond DA40D DiamondStar | `DA40D` | DA40 NG | LMain=14->21 RMain=14->21 | 130 / 130 | 682 / 1076 | 1 |
| Diamond DA42 Twin Star | `Diamond DA42` | DA62 | LAux=18.5->13 LMain=26->26 RMain=26->26 RAux=18.5->13 | 161 / 171 | 1794 / 1796 | 0.63 |
| Beechcraft King Air 300 | `King Air 300` | King Air 350i | LAux=79.5->80 LMain=190->190 RMain=190->190 RAux=79.5->80 | 257 / 300 | 1542 / 2412 | 1 |
| Piper PA-42-1000 Cheyenne 400 | `Piper Cheyenne 400` | King Air 350i | LAux=79.5->40 LMain=190->250 RMain=190->250 RAux=79.5->40 | 300 / 300 | 1657 / 2591 | 1 |
| Socata TBM 850 | `Socata TBM850` | TBM 930 | LMain=150.5->150 RMain=150.5->150 | 310 / 330 | 1603 / 2675 | 1 |
| Aviat A-1 Husky | `Aviat A-1 Husky` | XCub | LMain=23->26 RMain=23->26 | 121 / 126 | 699 / 983 | 1 |
| Cessna L-19/O-1 Birddog | `BirdDog` | XCub | LMain=23->22 RMain=23->22 | 125 / 126 | 688 / 832 | 1 |
| DeHavilland DHC-3 Otter | `DHC-3 Otter` | DHC-2 Beaver | Center1=35->62 Center2=35->103 Center3=25->51 | 115 / 109 | 955 / 942 | 1 |
| Cessna 195 | `Cessna 195` | Cessna 185F Skywagon | LMain=32.5->40 RMain=32.5->40 | 145 / 147 | 892 / 887 | 0.73 |
| Lancair IV-P | `Lancair IV-P` | C400 Corvalis TT | LMain=53->47 RMain=53->45 | 230 / 235 | 1008 / 1002 | 0.78 |
| Piper PA-28 Warrior | `Piper Warrior` | PA-28-236 Dakota | LMain=36->24 RMain=36->24 | 115 / 142 | 502 / 503 | 0.76 |
| Piper PA-28 Arrow | `PA-28 Arrow` | PA-28-236 Dakota | LMain=36->37 RMain=36->37 | 140 / 142 | 1036 / 1034 | 0.57 |
| Socata TBM 700 | `TBM 700` | PC-12 NGX | LMain=203->140 RMain=203->140 | 255 / 290 | 1428 / 1582 | 1 |
| Bell 206B | `Bell 206B` | R66 | Center1=75->91 | 115 / 110 | 361 / 433 | 1 |

- Sim ranges are estimates from the burn rate on each plane's selection screen, not measured.
- The C172 and Caravan keep their small reservoir tank (1.6 and 3.5 gal), which FSE doesn't know about.
- The Otter carries only about 280 lb besides the pilot with full tanks; the Beaver's maximum weight is far below a real Otter's.
- The R66's tank is moved 0.6 ft to the centreline for the Bell 206B: the sim calls an off-centre tank "left main", and FSE wants a centre one.
- The Tomahawk has almost no payload with full tanks: the CTSL's maximum weight is only 992 lb.
- The tiles on the selection screen are plain title cards.

## Checked in the sim

- `tools/check_aliases.py` (2026-12-30): the sim lists all 24 titles, and all 24 have FSE's tank sizes in FSE's tank slots.
- `tools/load_test.py`: all 24 load as the user's plane, and with every tank full and a 190 lb pilot all are under the maximum weight. The tightest are the Tomahawk (27 lb to spare), the Cessna 162 (248 lb) and the Otter (285 lb). The engine ran in 20. It didn't start in the Lancair, Warrior, Arrow or Bell 206B, but nor did it in the stock C400, Dakota and R66 loaded the same way (from a Cessna 152 flight file), so start those four by hand once.
- Not tested: takeoffs, cruise speed, real fuel burn, and FSE itself (renting a plane and starting a flight). A flight file loaded through SimConnect leaves the plane fixed in place, so these need a flight started from the menus.

## Rebuilding

`tools/gen_aliases.py` writes everything under `PackageSources`, the package definition and the project file, so edit the tables in it rather than the presets. It reads the stock presets through DevMode's VFS projection, so run it with the sim open and the projection started. Then close the sim and run `build.bat fse-aliases` from the repo root. If there is no `layout.json` in the package afterwards, build again. More ideas are in [`docs/fse/alias-candidates.md`](../docs/fse/alias-candidates.md).
