# MSFS 2024 planes against FSEconomy

Audited 2026-12-30: William's install (basic edition plus Community add-ons) against the FSE feeds in this folder. FSE recognizes a plane by the `title` in its `aircraft.cfg`, then applies its own tanks, speed and burn for that model. Tanks are US gallons, left to right; speeds are knots true. Stock figures come from the planes' own config files, read through DevMode's VFS projection.

The FSE client reads tank slots, and the sim works those out from each tank's position. The slots were checked in the sim for the planes the aliases use (2026-12-30), and not for the rest.

- The aliases made from this: [`aircraft-fse-aliases`](../../aircraft-fse-aliases/README.md).
- What a later session could make: [`alias-candidates.md`](alias-candidates.md).

## Exact matches

The title is already an FSE alias, and every tank is the size FSE expects.

| Plane | FSE model | Tanks |
|---|---|---|
| Bonanza G36 | Beechcraft Bonanza A36 (or V35, by variant) | 40/40 |
| Cessna 152 (Asobo and WBSim) | Cessna 152 Aerobat | 13/13 |
| Douglas DC-3 | Douglas DC-3 | 202/200/200/202 |
| PC-12 NGX | Pilatus PC-12 | 203/203 |
| XCub, NXCub | Cub Crafters XCub (MSFS) | 23/23 |
| Savage Cub | Savage Cub (MSFS) | 9/9 |
| Robin DR400 | Robin DR400-100 Cadet (MSFS) | 29 |
| Curtiss JN-4 Jenny | Curtiss JN-4 Jenny | 20 |
| Pitts S1 and S2 | Aviat Pitts Special (MSFS) | 20/15 |
| DHC-2 Beaver | DeHavilland DHC-2 Beaver | 35/35/25 |
| Dash 8 Q400 (Community) | Bombardier Dash-8 Q400 | 886/886 |

The DHC-6-300 Twin Otter's own tanks (181/197, tips 37/37) match the FSE "Aerosoft Extended" entry exactly, but the zkjb overlay changes them in the default preset. One Beaver variant (Wheels / Cargo / Radio + ADF) is aliased to the Beagle Basset in FSE: don't fly that one for a Beaver.

## Near matches

The title is an FSE alias of the right model and the tank layout is the same, but the sizes differ a little.

| Plane | FSE model | Sim tanks | FSE tanks |
|---|---|---|---|
| Mudry CAP 10 | Mudry CAP 10 (MSFS) | 20/20 | 20/21 |
| King Air 350i | Beechcraft King Air 350 | 79.5/190/190/79.5 | 80/190/190/80 |
| DHC-4 Caribou (Community) | DeHavilland DHC-4 Caribou | 414/414 | 415/415 |
| DA62 | Diamond DA62 | 18.5/26/26/18.5 | 18/26/26/18 |
| Citation CJ4 | Cessna Citation CJ4 (MSFS) | 435/435 | 430/430 |
| Vision Jet | Cirrus Vision SF50 | 149/149 | 147/147 |
| TBM 930 | Socata TBM 930 (MSFS) | 150.5/150.5 | 146/146 |
| C208B Grand Caravan | Cessna 208 Caravan | 168/168 + 3.5 reservoir | 166/166 |
| C172SP | Cessna 172 Skyhawk | 28/28 + 1.6 reservoir | 27/27 |
| 737 MAX 8 | Boeing 737-800 | 1273/4274/1273 | 1288/4299/1288 |
| Robinson R66 | Robinson R66 Turbine | 75, seen as left main | 73, centre |
| T206H (Community) | Cessna 206 Stationair | 46/46 | 44/44 |
| Fokker F27-500 (Community) | Fokker F27-500 Friendship | 669/669 + 13/13 | 650/650 |
| C400 Corvalis | Columbia 400 | 53/53 | 49/49 |
| PA-28-236 Dakota | Piper PA-28 Dakota | 36/36 | 39/39 |
| H125 | Eurocopter AS-350 Ecureuil | 160 | 143 |
| PBY-5A Canso (Community) | Consolidated PBY5 Catalina | 870/870 + 64/64 | 875/875 |

Matched already by our own packages: Cessna 185 and 182 (`aircraft-c185`), Goose and Turbo Goose (`aircraft-g21`), Dash 8 100 and Jetstream 41 (`aircraft-es30`).

## Recognized, but the tanks are wrong

FSE knows the title, but the tanks differ too much in size or layout.

| Plane | FSE takes it for | Sim tanks | FSE tanks |
|---|---|---|---|
| DA40 NG | Diamond DA40D | 14/14 | 21/21 |
| Flight Design CTSL | Piper Tomahawk | 17/17 | 15/15 |
| JMB VL-3 | Liberty XL2 | 11.6/11.6 | 14/14 |
| Icon A5 | Scout or Super Cub | 20, one tank | 18/18 |
| Pilatus PC-6 | Pilatus PC-6 Porter | 92/92 | 64/87/87/64 |
| Extra 330 | Vans RV-7 | 40/40/16/2 | 25/25 |
| Bell 407 (iniBuilds) | Bell 407 | 65/65 | 127, one tank |
| UH-1H | Bell UH-1H Huey | 42.5/42.5/123.5 | 220, one tank |
| EC135 | Airbus H135 HPG | 167/17/16 | 16/156/57/15 |
| CL-415 | Bombardier CL-415 | 786/786/20/20 | 776/2045/776 |
| A310, A320neo, A321, A330, Beluga | Airbus A320 or A321 | varies | varies |
| 747-8 | Boeing 747-400 | different layout | |
| Cessna 170B, 180 (Community) | Cessna 172, Super Pacer | 18.5/18.5, 30/30 | 27/27, 22/22 |
| Draco X | PZL Wilga | 10.5/10.5/60/60 | 22/22 |

## Not recognized at all

AT-802, Cabri G2, Optica, Stemme S12-G, F/A-18E (one title is taken as a Learjet 24), A-10C, Edge 540, MXS-R, Skyship 600, Goodyear Blimp, Spirit of St. Louis, Hercules H-4, Magni M24, Powrachute, XB-1, eVTOLs.

## Overlays with no plane

These `zkjb` and similar Community packages only hold an alias preset, and the plane underneath isn't installed: Aerostar 600, Saab 340B, King Air C90 GTX, PC-24, C-130 (`dirty30`), 787. Three working overlays don't match FSE's tanks exactly: Bell 407 (3/127 against 127), UH-1H (2.5/2.5/220 against 220), Twin Otter (adds four 2-gallon tanks).
