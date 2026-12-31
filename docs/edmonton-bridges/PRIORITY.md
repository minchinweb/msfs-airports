# Edmonton bridges: master priority

Last updated: 2026-12-21 (new river crossings, now R284 to R296 and R323 to R332, placed in section 6). Handoff checklist for the bridge packages in `scenery-alberta-vfr`. A ticked box means the structure is modelled (Tier 2 models built 2026-10-15); it does not mean seen in the sim. Records checked 2026-11-23: R316, R317 (Alberta bridge records), H52, H39, R302 (notes only, or corrected; see `STATUS.md`). Work the empty boxes from the top. A later session should not re-rank from scratch; the scores below are the reason for the order. An empty box is unbuilt. Section 1 was modeled on 2026-10-14 (see `MODEL-NOTES.md`; built and compiled, not yet seen in the sim).

This file covers every structure in `bridges.md`, `freeway-bridges.md`, and `lrt.md`, plus the bridges that exist only as crosses on `edmonton-bridges-map.png` (the Yellowhead row beside CYXD, and the Mill Creek trestle). Codes match `draw-map.py`. A number is used once, whatever the letter. Yellowhead is 58–87, the North Saskatchewan is 284–332 and Whitemud is 333–343 (see `RENUMBERING.md`); the other bridges are 27–57, 92–136 and 281–283. Above-ground stops are P137–P189 and at-grade track sections are K190–K253, both listed in `lrt.md`. B254 is the Muttart Conservatory. B255 is the Fairmont Hotel Macdonald. F256 is the 100 Street funicular. V257 is the Edmonton Queen. N258 is the Grierson Hill Bridge, N259 is Rossdale Road over McDougall Hill, and N260 is the Low Level south roadworks. An Alberta bridge file number such as B065 is not one of these codes. Centres are the inventory centres, not abutment surveys. Deck geometry for the plotted road and river bridges is already in `bridge-geometry.json`. LRT centreline geometry is in `lrt-tracks.json`.

**Elevation blocker answered (2026-10-14).** Deck and river heights from the 2018 LiDAR are in `ELEVATION.md`; the gauge, its datum and the river's seasonal range are in `RIVER-LEVEL.md`; aerials, DEM clips and night photos are in each `reference/<site>/` folder and described in `DATA-SOURCES.md`. Each `MODEL-HANDOFF.md` now has an Update block with the site's numbers. What still blocks is ranked in `BLOCKERS.md`. Street-level Mapillary frames are in each folder's `street/` (status in `STATUS.md`, 2026-11-23 section). Open photos are still missing for G116, G119, H39, H52, T131, T133 and Y86.

The package is the present-day city. Do not rebuild a demolished span. The historic CYXD airport is a separate package; these bridges are what a flight in the current sim sees around it.

## How a bridge scored

Two scores, each 1–5. Order is Look + Where. A neighbour that would leave a hole in the same glance is pulled into the same box even if its own score is lower.

**Look** is the silhouette at 1,000–3,500 ft AGL.

| Look | What earns it |
| --- | --- |
| 5 | A shape you can name: steel truss, tied arch, extradosed pylons, open-spandrel or network arch, a guideway about a kilometre long, a three-level flyover. |
| 4 | A long or wide deck that holds together as one object: an eight-lane river bridge, a triple crossing, a system interchange. |
| 3 | A deck that reads against the valley, a ravine, or a rail yard. A footbridge only if it sits in open valley. |
| 2 | An ordinary freeway girder, a short LRT span, a small footbridge. |
| 1 | A diamond or partial cloverleaf over an arterial, and not on a published route. At 2,000 ft it is a speck. A cloverleaf that is a named checkpoint is a 3: the loops are the landmark. |

**Where** is how often it is in the windscreen on a VFR flight among CYXD, CYED, CYEG, CZVL, CFB6, and CEZ3. The CYXD thresholds used for the offsets are the ones in `airport-cyxd` scenery:

| Runway | Threshold | The airplane is coming from |
| --- | --- | --- |
| 34 | 53.5664, -113.5128 | South, over the downtown valley. Extended centerline is longitude -113.513. |
| 30 | 53.5684, -113.5143 | Southeast, up the east side of the valley. |
| 16 | 53.5780, -113.5128 | North, across the Yellowhead. |
| 04 | 53.5723, -113.5266 | Southwest, across the Groat ravine, and further out toward West Edmonton Mall. |

| Where | What earns it |
| --- | --- |
| 5 | On a CYXD final inside 5 km and within 0.8 km of the extended centerline, the access bridge on one of the six fields, or a named checkpoint on the Edmonton VFR terminal chart. |
| 4 | On a CYXD final inside 8 km and within 2 km of the centerline, or an interchange on a published helicopter route. The City Centre heli chart flies those at 3,000 ft ASL, about 800 ft above the field, so the exchange is the picture. |
| 3 | On a VFR line between the fields (Henday, Yellowhead, Whitemud, QE2, Sherwood Park Freeway, Manning) and big enough to see at enroute altitude. |
| 2 | On that line only as a speck, or a modest structure inside the ring and off the finals. |
| 1 | Off those lines. A flight has to go looking. |

The plates are `docs/cyxd/charts/procedures-2010/vfr-vtpc.png` (checkpoints and coordinates on `vfr-vtpc-cont.png`, transcribed in `docs/cyxd/procedures-2010.md`) and `heli-vtpc.png`. The named fixes that are bridges or exchanges: **Bridges** (VCBRG, the Beverly / Clover Bar crossing), **Quesnell Bridge** (VCQSN), **Bremner Cloverleaf** (VCBCL, Highway 16 / Highway 21), **Sherwood Park Cloverleaf** (VCSWP, Sherwood Park Freeway / Henday). **Shopping Mall** (VCSHP) is West Edmonton Mall, already on the T131 box. **City Limits** (VCCTY) sits between the west Henday interchanges and is not its own bridge. Cement Plant, Big Lake, and the other town checkpoints are not bridges.

The helicopter chart itself names routes rather than interchanges. All of them are 3,000 ft ASL. The northwest route follows Yellowhead Trail, so the exchanges along that trail are the fixes. The south route passes Molson's, Hawrelak Park, and the University Hospital, which is the downtown valley and the Groat stack. The west route is 111 Avenue and has no freeway bridge. A dotted northeast route leaves the top of the sheet.

Other factors, applied on the line rather than as a third number:

- **Hole in the scene.** High Level without Menzies, one Low Level span without the other, an LRT bridge without the road bridge it stands beside.
- **Already open, versus still rising.** T131–T135 are under construction in 2026. Model the finished bridge. Do not invent a half-built stage. An open bridge of the same score comes first.
- **One model, many placements.** A truss, an arch, and a guideway are each custom. Diamonds and ordinary freeway girders share one overpass model. Do not sculpt them one by one.
- **Stock scenery.** Before building tier 1, look at what the sim already draws. A wrong High Level outranks a missing diamond. A generic deck already in the sim is not a reason to skip a tier 1 bridge.
- **Not a bridge.** At-grade stations, the 23 Avenue underpass, and unfunded alignments are listed so they are not lost. They are not bridge tasks.
- **CYXD footprint.** Do not place anything whose centre falls inside the polygon named `CYXD Airport Area` in `airport-cyxd/PackageSources/Scenery/airport-cyxd/CYXD.xml`. That polygon is the airport package's ground, from about 53.563 to 53.582 and -113.530 to -113.505. Two stations are inside it: NAIT / Blatchford Market and Blatchford Gate. No bridge centre is. The airport package owns that ground.

## 1. Downtown valley

One scene. Runway 34 looks straight down this valley. Runway 30 looks up the east side of it. Do the whole tier before anything in tier 2.

- [x] **R306 High Level** and **R305 Dudley B. Menzies**, one task. 53.531, -113.511 and 53.531, -113.512. Look 5, Where 5. Steel truss, about 777 m, deck about 46 m above the river, streetcar on the upper deck. Menzies is the Capital Line deck hard against it. The mapped elevated run is longer than the river span: about 685 m per track, from the downtown portal at 53.5327, -113.5108 to the University tunnel at 53.5273, -113.5156. Both sit about 0.2 km off the runway 34 centerline, 3.9 km south of the threshold. Custom. The truss is lit at night. Leaving either one out is a hole.

- [x] **R307 Walterdale**. 53.529, -113.502. Look 5, Where 5. Tied arch, two 56 m arches, no piers in the river. About 0.8 km east of the runway 34 centerline, 4.1 km out. Custom. This is the 2017 structure. The 1913 truss was demolished in 2017; do not model it.

- [x] **R310 Tawatinâ**, including the elevated guideway south of the river. 53.5401, -113.4772. Look 5, Where 5. Extradosed concrete box, pylons 24–30 m above the deck, pedestrian deck hung underneath. About 0.4 km off the runway 30 centerline, 4.0 km out. The mapped bridge ways continue south to about 53.5374, over 98 Avenue and down to the Muttart ramp (about 470 m per track from 53.5416). That south run is part of this box, not a second bridge. Custom. The Muttart stop, P152 (53.53621, -113.48000), is the platform slab and low canopy at the bottom of this ramp. Build it with the bridge, and build B254, the Muttart Conservatory, with the stop. The pyramids and the support greenhouses are B254. They are the landmark in this picture. The briefs are in `reference/P152-muttart/` and `reference/P152-muttart/B254-conservatory/`. On the south bank between this bridge and the Low Level, the Edmonton Queen is docked at Rafter's Landing. The code is V257. The brief is in `reference/V257-river-queen/`.

- [x] **R311 Dawson**. 53.549, -113.467. Look 5, Where 4. Truss. About 0.8 km off the runway 30 centerline, 3.7 km out. Custom. Not the same truss as the High Level; do not reuse that model.

- [x] **R309 Low Level** and **R308 James MacDonald**, one task. 53.538, -113.487 and 53.536, -113.488. Look 4 and 3, Where 4. Two Low Level spans side by side (1900 and 1948) plus the 1971 girder. About 1.0–1.2 km off the runway 30 centerline. Do all three decks. One span alone reads as a mistake. With the north end, include the Grierson Hill Bridge (also the Grierson/McDougall Overpass), Grierson Hill Road over McDougall Hill Road, centre 53.538564, -113.488789. It is not a Low Level deck. The code is N258. The brief is in `reference/N258-grierson/`. On the same north bank, include the 100 Street funicular, with the Frederick G. Todd Lookout and the pedestrian bridge over Grierson Hill Road. The mapped footbridge centre is 53.539305, -113.487472. The code is F256. The brief is in `reference/F256-funicular/`. Above that funicular, include B255, the Fairmont Hotel Macdonald. The published spelling is Macdonald. Outline centre 53.540305, -113.489500. The brief is in `reference/B255-hotel-macdonald/`. Include the Rossdale Road Bridge over McDougall Hill Road, also called the Rossdale/McDougall Overpass. The 2013 news name is Rossdale Road Bridge over MacDougall Drive. Way 37120045, centre 53.537724, -113.493132. The code is N259. The brief is in `reference/N259-rossdale-mcdougall/`. On the south bank, the roadworks are N260. Omit the Scona Road Bridge (B065), Scona Road over Connors Road, centre 53.533941, -113.483610. It sits on the wooded slope. Model the 98 Avenue spans at the valley floor with this south end. Eastbound is City bridge B126. The brief is in `reference/N260-scona-connors/`. On the south bank between this bridge and the Tawatinâ, include the Edmonton Queen docked at Rafter's Landing, mapped pier centre 53.5395342, -113.4818826. The code is V257. The brief is in `reference/V257-river-queen/`.

## 2. Landmarks on a VFR line

The first four boxes are named fixes on the Edmonton VFR terminal chart. Then the open landmarks, then the two structures still rising. Each is custom, except where the line says the loops can share a cloverleaf model.

- [x] **R316 Beverly**, **R317 Clover Bar**, and **R318 Clover Bar Railway**, one task. 53.571, -113.373 / 53.572, -113.372 / 53.573, -113.372. Look 4, Where 5. This crossing is the VFR checkpoint **Bridges** (VCBRG, N53° 34.30′ W113° 22.30′). Three decks. Do all three. It is not on a runway centerline.

- [x] **R302 Quesnell**. 53.507, -113.567. Look 4, Where 5. The VFR checkpoint **Quesnell Bridge** (VCQSN, N53° 30.25′ W113° 34.00′). Whitemud Drive, eight lanes. About 3.4 km off the runway 34 long final at 6.6 km. Wide deck, not a truss. With it, place **W337 Fox Drive (Campbell Bridge)**, 53.5032, -113.5610, the creek span beside it. W337 was left off the freeway list.

- [x] **Y86 Bremner Cloverleaf**. 53.5702, -113.2461. Look 3, Where 5. Highway 16 / Highway 21. The VFR checkpoint **Bremner Cloverleaf** (VCBCL, N53° 34.30′ W113° 14.70′). It was on the cross list. The loops are the landmark, so this is not a diamond speck. Model the cloverleaf.

- [x] **H52 Sherwood Park Cloverleaf**. 53.513, -113.344. Look 3, Where 5. Sherwood Park Freeway / Henday. The VFR checkpoint **Sherwood Park Cloverleaf** (VCSWP, N53° 31.00′ W113° 20.50′). The freeway's own bridges through the interchange. Model the interchange, not a single girder.

- [x] **H39 Henday / Yellowhead west**. 53.574, -113.662. Look 4, Where 4. System interchange, ten bridge ways. The northwest helicopter route follows Yellowhead Trail at 3,000 ft ASL and meets the ring here. A CZVL arrival comes down the same side. **City Limits** (VCCTY, N53° 33.00′ W113° 39.00′) sits between this interchange and **H38 Henday / Stony Plain Road** (53.540, -113.659); place H38 in this box (H38 modelled 2026-12-23, `tools/site_h38.py`, a separate interchange 3.7 km south; see `reference/H38-henday-stony-plain-road/HANDOFF-T2.md`). Flyovers are the part that reads. Ramps can be the shared girder.

- [x] **H27 Henday / Calgary Trail / Gateway Boulevard** and **H28 Blackmud Creek arches**, one task. 53.437, -113.491 and 53.4348, -113.5134 (corrected 2026-11-23: the creek is 1.5 km west of the interchange, not at -113.496; built, see `reference/H27-calgary-trail-gateway/HANDOFF-T2.md`). Look 5, Where 4. Three-level interchange, trellis beams at a high skew, twelve bridge ways. The arches are three cast-in-place open-spandrel spans west of it (two Henday carriageways and a ramp), deck about 17 m above the creek, opened 2005. This is the landmark on a north departure from CYEG. The arches without the interchange, or the interchange without the arches, leaves a hole.

- [x] **T127 Davies Elevated Guideway** and **Davies station**, one task (built 2026-11-23, see `reference/T127-davies/HANDOFF-T2.md`). Centre 53.5003, -113.4486. Station 53.49988, -113.44415. Look 5, Where 3. About 1.49 km per track, from 53.5049, -113.4549 to 53.4956, -113.4423. It clears Argyll Road, the CP and CN tracks, and 75 Street. The 2019 count was 38 spans. Piers through the station are circular; elsewhere the top of the pier is a split shaft. Station is three storeys on the deck, centre platform, curved roof, 1,300-stall park and ride. About 2 km off the runway 30 extended centerline at 8 km, so it is in the side window of a long final and it is large enough to read. First LRT model. Full pier and girder limits are in `lrt.md`.

- [x] **H30 Whitemud Creek arch**. 53.4286, -113.5630 (surveyed 2026-11-23 from the OSM ways and the 2019 aerial; the `draw-map.py` estimate, 53.448, -113.560, was 2.2 km north). Look 5, Where 3. Not a deck: the southwest Henday runs on fill, and Whitemud Creek and a path pass under it through a 20 m semi-circular arch tunnel, between 111 Street and Rabbit Hill Road. Each portal is the arch shell cut back to a D, open to the sky, and a 14 m oculus opens in the median. One span, not the Blackmud model. Modelled 2026-11-23 (`tools/site_h30.py`, see `reference/H30-whitemud-creek/HANDOFF-T2.md`); built (exit 0), not seen in the sim.

- [x] **H50 Henday / Yellowhead east**. 53.568, -113.345. Look 4, Where 4. Hybrid interchange: braided ramps, a railway through the middle, third-level flyovers. It sits on Yellowhead between the Bridges checkpoint and Bremner Cloverleaf, and it is the junction for a CFB6 or CYED arrival that has come down Manning Drive. Custom flyovers; the ramps can be the shared girder. Modelled 2026-12-14 (`tools/site_h50.py`, twelve Alberta decks of files 76652, 76650 and 78972, see `reference/H50-yellowhead-east/HANDOFF-T2.md`); built (exit 0), not seen in the sim.

- [x] **T135 Anthony Henday LRT bridge, Heritage Valley**. 53.4354, -113.5237. Look 5, Where 3. Under construction. Two steel network arches on a 49° skew, plus two concrete-girder approach spans, one rectangular median pier. Piling was underway in March 2026 and arch steel was arriving in June 2026. Model the finished arches. This is the bridge a south departure toward CYEG will see. Place it with H27/H28, not as a separate art style. Clearance and pier rules are in `lrt.md`. Modelled 2026-12-21 (`tools/site_t135.py`) as the finished bridge: form from the design-build agreement and the City renderings, spans, rise and levels estimated; see `reference/T135-heritage-valley/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

- [x] **T131 87 Avenue elevated guideway**, with the **West Edmonton Mall** and **Misericordia** stations. Guideway 53.5205, -113.618. Stations 53.5206, -113.624 and 53.5197, -113.613. Look 5, Where 5. Under construction through 2028. Nearly 2 km on 46 Y-shaped piers, between 178 Street and 165 Street. The mall is the VFR checkpoint **Shopping Mall** (VCSHP, N53° 31.50′ W113° 37.00′), and the guideway is on it, about 1.4 km off the runway 04 long final at 8 km. Model the finished guideway and the two elevated stations. Do this after the open landmarks above. With it, place **T132** (53.5224, -113.6584, the LRT span on the south side of the existing 87 Avenue bridge) and **H37 Henday / 87 Avenue** (53.5228, -113.6592). H37 was left off as a partial cloverleaf. T132 stands beside that road bridge, so the road bridge is part of this box. T131, P163 and P164 modelled 2026-12-21 (`tools/site_t131.py`), finished form, levels and pier stations estimated; see `reference/T131-87-avenue/HANDOFF-T2.md`. Built (exit 0), not seen in the sim. H37 and T132 modelled the same day as one model (`tools/site_h37.py`); see `reference/H37-henday-87-avenue/HANDOFF-T2.md`.

## 3. Yellowhead exchanges on the published routes

The northwest helicopter route is Yellowhead Trail at 3,000 ft ASL, about 800 ft above the field. The VFR chart then carries the same highway east through **Bridges** to **Bremner Cloverleaf**, and west to the Henday. At that height these are not specks. One interchange model, in this order, before the ordinary decks in the next section. Centres marked estimated come from the street grid in `draw-map.py` and were not in the written freeway tables. Survey those before placing. None of these centres fall inside the CYXD airport polygon.

West from the field, the helicopter route, until H39:

- [x] **Y71 Yellowhead / St. Albert Trail**. Estimated 53.578, -113.548. About 2.3 km west of the runway 16 centerline. The real centre is 53.5811, -113.5570. Modelled 2026-12-21 (`tools/site_y71.py`): Alberta 79068-1 and the path bridge 79068-2; see `reference/Y71-yellowhead-st-albert-trail/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y70 Yellowhead / 156 Street**. Estimated 53.578, -113.596. The real centre is 53.5789, -113.5907. Modelled 2026-12-21 (`tools/site_y70.py`): Alberta 85162-1 and the CN overpass 85163-1 just north; see `reference/Y70-yellowhead-156-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y68 Yellowhead / 170 Street**. 53.573, -113.615. Surveyed. Modelled 2026-12-21 (`tools/site_y68.py`): Alberta 79483-1 and the two CN overpasses 78239-1 and -2 just north; see `reference/Y68-yellowhead-170-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y67 Yellowhead / 178 Street**. 53.572, -113.631. Surveyed. Was on the include list. Modelled 2026-12-21 (`tools/site_y67.py`): Alberta 78728-1 and -2, Yellowhead Trail over the CN tracks; see `reference/Y67-yellowhead-178-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y65 Yellowhead / 184 Street**. 53.573, -113.639. Surveyed. Modelled 2026-12-21 (`tools/site_y65.py`): Alberta 85130-1; see `reference/Y65-yellowhead-184-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

East from the field, toward Bridges and then on to Bremner. H50 and Y86 are already in tier 2.

- [x] **Y75 Yellowhead / 97 Street**. Estimated 53.578, -113.489. About 1.6 km east of the runway 16 centerline. Not H45, which is 97 Street at the north Henday. The real centre is 53.5814, -113.4921. Modelled 2026-12-21 (`tools/site_y75.py`): Alberta 79365-1, one slab over the Yellowhead trench; see `reference/Y75-yellowhead-97-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y76 Yellowhead / 82 Street**. Estimated 53.578, -113.462. The real centre is 53.5822, -113.4673. Modelled 2026-12-21 (`tools/site_y76.py`): Alberta structure 41170, one slab over the Yellowhead trench; see `reference/Y76-yellowhead-82-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y77 Yellowhead / Wayne Gretzky Drive**. Estimated 53.578, -113.450. C123 Grant Moellmann, just south, is in the Capilano box. This is the interchange. The real centre is 53.5806, -113.4530. Modelled 2026-12-21 (`tools/site_y77.py`): Alberta 82246-1, one slab over the Yellowhead trench; see `reference/Y77-yellowhead-wayne-gretzky-drive/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y79 Yellowhead / 50 Street**. Estimated 53.576, -113.405. The real centre is 53.5824, -113.4183. Modelled 2026-12-21 (`tools/site_y79.py`): Alberta 82247-1, the L. Leclerc Bridge; see `reference/Y79-yellowhead-50-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y81 Yellowhead / Victoria Trail**. Estimated 53.574, -113.388. The real centre is 53.5748, -113.3836. Modelled 2026-12-21 (`tools/site_y81.py`): Alberta 78520-1; see `reference/Y81-yellowhead-victoria-trail/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y82 Yellowhead / 17 Street**. 53.5700, -113.3631. Just east of the Bridges checkpoint. Modelled 2026-12-14 (`tools/site_y82.py`): both 17 Street decks, B142 and B133, and the three CN rail bridges. Both decks are closed (2026-10-22) and are being replaced: B142 is being demolished and B133 comes down in 2027. They stay in the model for now, at William's request. See `reference/Y82-yellowhead-17-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y83 Yellowhead at Broadmoor Boulevard / Sherwood Drive**. 53.570, -113.333. Just east of H50. Modelled 2026-12-14 (`tools/site_y83.py`): the seven 2016 decks of Alberta files 76339, 76649 and 76648-7; see `reference/Y83-yellowhead-broadmoor/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y84 Yellowhead / Sherwood Drive**. 53.5703, -113.2954. Not Y83. Modelled 2026-12-14 (`tools/site_y84.py`): Alberta 76647-1, two 40.85 m spans carrying both carriageways and the Trans Canada Trail; see `reference/Y84-yellowhead-sherwood-drive/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y85 Yellowhead / Clover Bar Road**. 53.570, -113.271. Two lanes each way, between H50 and Bremner. Modelled 2026-12-14 (`tools/site_y85.py`): Alberta 76646-1 and -2 (1968, three box-girder spans), each with its off-ramp lane; see `reference/Y85-yellowhead-clover-bar-road/HANDOFF-T2.md`. Built (exit 0), not seen in the sim. With Y82 to Y85, Highway 16 is modelled from the Beverly / Clover Bar bridges to Bremner (Y86).
- [x] **Y69 CN over Yellowhead at 164 Street**. 53.576, -113.6044. Added 2026-12-21, not on the original list. Modelled 2026-12-21 (`tools/site_y69.py`): Alberta 79067-1 (B167), a curved single-track CN bridge; see `reference/Y69-yellowhead-cn-164-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y73 CN over Yellowhead at 121 Street**. 53.5807, -113.5306. Added 2026-12-21, not on the original list. Modelled 2026-12-21 (`tools/site_y73.py`): Alberta 79069-1 (B172) and 79069-2, two CN bridges; see `reference/Y73-yellowhead-cn-121-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y78 Yellowhead / Santa Rosa**. 53.57837, -113.449. Added 2026-12-21, not on the original list. Modelled 2026-12-21 (`tools/site_y78.py`): Alberta 77979-1 (B164), the CN and LRT corridor on a skewed slab; see `reference/Y78-yellowhead-santa-rosa/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y66 184 Street over CN at 118 Avenue**. 53.5699, -113.6401. Added 2026-12-22, not on the original list. Modelled 2026-12-22 (`tools/site_y66.py`): Alberta 85131-1 (B294), one skewed span just south of Y65; see `reference/Y66-184-street-cn/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Y80 CN over 50 Street**. 53.58353, -113.4183. Added 2026-12-22, not on the original list. Modelled 2026-12-22 (`tools/site_y80.py`): Alberta 82248-1 (B280), two tracks on four spans just north of Y79; see `reference/Y80-cn-50-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [ ] **Y72 Yellowhead / 127 Street**. 53.5809, -113.5413. New interchange, not in the Alberta export. OSM shows its bridges open and Yellowhead under construction (read 2026-12-21). The 2018 LiDAR and 2019 aerial show the old level crossing, so there are no heights to model from. Needs drawings, photos or newer LiDAR. **On hold (William, 2026-12-26):** its effect on CYXD is not known yet.
- [ ] **Y74 Yellowhead / 118 Street**. 53.5806, -113.5179. New interchange, Yellowhead on two bridges. OSM shows it under construction (read 2026-12-21). Same gap as Y72.

## 4. Completes a scene, or an ordinary deck on a final

Shared girders are fine here, except where the line says custom. Several of these were plotted as crosses. They outrank the remaining diamonds because they sit on a CYXD final or they finish a tier 2 scene.

- [x] **R304 Groat** and the ravine decks north and south of it, one task. Groat Bridge 53.537, -113.539 (Look 3, Where 4, about 1.7 km off the runway 34 centerline). The daytime south helicopter route passes Hawrelak Park and the University Hospital, so this stack is on that route. On the runway 04 short final, 1.2–2.0 km off the centerline at 2.5–3 km: **G116 Hawrelak access** (53.5322, -113.5383), **G117 102 Avenue** (53.5430, -113.5403), **Z125 Wellington** (53.5431, -113.5481), **T133 Stony Plain Road** (53.5478, -113.5458), **G119 107 Avenue** (53.5510, -113.5498). G117, Z125, G118, G119, and G116 were left off the freeway list. **G118 is the old Stony Plain Road span, demolished in 2023. Do not model it.** T133 is the replacement: a single span of at least 46 m, no piers, road and Valley Line together, still under construction. Model the finished T133. The river-span brief is in `reference/R304-groat/`. The ravine briefs are in `reference/G116-hawrelak/`, `reference/G117-102-avenue/`, `reference/Z125-wellington/`, `reference/T133-stony-plain/`, and `reference/G119-107-avenue/`. Modelled 2026-12-25 (`tools/site_r304.py`, `site_g116.py`, `site_g117.py`, `site_z125.py`, `site_t133.py`, `site_g119.py`, on the shared `tools/groat.py`), with **G347 Groat Road over Victoria Park Road** (53.5399, -113.5381, `site_g347.py`), a bridge that was missing from the inventory. Z125 is largely assumed until the new bridge can be photographed. See each folder's `HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

- [x] **R312 Capilano** and the decks on the same road. Capilano 53.556, -113.439 (Look 3, Where 3, about 2.6 km off the runway 30 centerline). Pulled up from the cross list: **C120 106 Avenue** (53.5493, -113.4387, the south approach), **C121 Ada Boulevard** (53.5602, -113.4427), **C122 112 Avenue** (53.5629, -113.4465), **C123 Grant Moellmann** (53.5754, -113.4530). Moellmann is the long span over the rail yard just south of the Yellowhead, about 2.3 km off the runway 22 final at 3.3 km. Give Moellmann its own length. The others can be the shared girder. Modelled 2026-12-14: R312 (`tools/site_r312.py`, Alberta 76741-1) and C120 to C123 (`tools/site_c120.py` to `site_c123.py`, configurations for `tools/interchange.py`); see `reference/R312-capilano/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

- [x] **H47 Manning / Henday**. 53.631, -113.381. Look 3, Where 4. East departure from CYED and the inbound line from CFB6. More Henday bridges continue at 53.625, -113.372 and 53.624, -113.369; those decks are part of this interchange, not extra landmarks. Modelled 2026-12-24 (`tools/site_h47.py` and `tools/site_h47e.py`: Alberta 85097-1 to -7, 85098-1 to -4, 85099 and 85100); see `reference/H47-henday-cn-victoria-trail/HANDOFF-T2.md` and `reference/H47-henday-manning-drive/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

- [x] **H54 Highway 14 / Henday**. 53.449, -113.336. Look 3, Where 4. Layer 2 flyover. The ring crossing on the way in from Cooking Lake. Modelled 2026-12-14 (`tools/site_h54.py`): Alberta 85071-1 to -5, five weathering-steel decks; see the docstring and `reference/H54-henday-highway-14/NOTES.md`. Built (exit 0), not seen in the sim.

- [x] **H53 Henday / Whitemud east**. 53.4829, -113.3427. Look 3, Where 3. The CEZ3 section of `freeway-bridges.md` includes this interchange and the layer 2 Whitemud flyover at 53.482, -113.364. The cross list also plots H53. Treat the flyover as in scope. **W343 Whitemud / 17 Street** (53.482, -113.364) is the flyover just west of it; place W343 in this box. W343 is not the south-ring Henday crossing at 17 Street (that one is H55, still in tier 6). H53 modelled 2026-12-15 (`tools/site_h53.py`): Alberta 81157-1 and -2, both four-span decks; see `reference/H53-henday-whitemud-east/HANDOFF-T2.md`. Built (exit 0), not seen in the sim. W343 modelled 2026-12-24 (`tools/site_w343.py`): Whitemud over 17 Street (85248-1) and over CN (85046-1); see `reference/W343-whitemud-17-street/HANDOFF-T2.md`. Not seen in the sim.

- [x] **R298 Constable Travis Jordan** and **R299 Constable Brett Ryan**, one task. Both centres 53.460, -113.615. Look 3, Where 3. Southwest Henday twin over the river. Eastbound and westbound are separate spans. Do both. Modelled 2026-12-26 by `tools/site_r298.py`; not seen in the sim.

- [x] **R319 Henday northeast river**. 53.608, -113.354. Look 3, Where 3. Two spans, seven lanes, on the ring between CYED and the Yellowhead. No separate memorial name. Do both spans. Modelled 2026-12-14 (`tools/site_r319.py`): Alberta 77081-1 to -3, both decks and the path hung under the southbound deck; see `reference/R319-henday-northeast-river/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

- [x] **H36 Henday / Whitemud west**. 53.512, -113.659. Look 3, Where 3. West-side system interchange. A single ramp bridge at 53.519, -113.657 is the braid up to 87 Avenue; it belongs in this box. H37, the 87 Avenue crossing just north, is already in the T131 box. Modelled 2026-12-26 by `tools/site_h36.py`; not seen in the sim.

- [x] **W340 Whitemud / Calgary Trail**. 53.4804, -113.4938. Look 3, Where 3. Left off the freeway list. This is Whitemud's own Calgary Trail interchange, not H27. About 1.4 km off the runway 34 long final at 9.5 km. Place it as an interchange, not as a diamond speck. Modelled 2026-12-26 by `tools/site_w340.py`; not seen in the sim.

- [x] **S104 Sherwood Park Freeway at 82 Avenue and Argyll Road**. 53.5180, -113.4735. Look 3, Where 3. Left off. OpenStreetMap calls the viaduct Mill Creek Bridge. About 1.9 km off the runway 30 final at 6 km. This is not the wooden Mill Creek trestle (Z124, last section). Modelled 2026-12-24 (`tools/site_s104.py`): Alberta 06617-1, eight spans. Built (exit 0), not seen in the sim.

- [x] **W339 Rainbow Valley**. 53.483, -113.555. Look 3, Where 3. Whitemud over Rainbow Valley Road and Whitemud Creek, between the west Henday interchange and Quesnell. Place it in the same Whitemud Creek pass as R302 and W337. Modelled 2026-12-26 by `tools/site_w339.py`; not seen in the sim.

- [x] **Q96 QE2 / Airport Road**. 53.309, -113.549. Look 2, Where 5. The airport access bridge east of the CYEG terminal. A shared girder. It is on this tier because a flight to CYEG cannot miss it, not because the deck is interesting. Modelled 2026-12-26 by `tools/site_q96.py`; not seen in the sim.

- [x] **H45 Henday / 97 Street**. 53.647, -113.491. Look 2, Where 4. Partial cloverleaf, exit 39, about 1.3 km off the runway 16 long final at 7.7 km. The line from CYXD up to Namao. Shared girder. Modelled 2026-12-24 (`tools/site_h45.py`: Alberta 85093-1, -2); see `reference/H45-henday-97-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

## 5. Included corridors, shared girder

One overpass model, placed in this order. None of these is a landmark. They are already on an include list, on a line between the fields, and they should exist before any later diamond. The Yellowhead exchanges are in section 3, not here.

- [x] **T129 Capital Line over Whitemud**. 53.4828, -113.5165. Look 2, Where 3. Mapped deck about 83 m. About 50 m off the runway 34 extended centerline at 9 km. It reads as the freeway crossing, not as a landmark. Place it with the south Whitemud work. Modelled 2026-12-26 with W388 by `tools/site_w388.py`; not seen in the sim.
- [x] **T130 Capital Line over 118 Avenue**. 53.5704, -113.4586. Look 2, Where 3. Mapped deck about 62 m, beside Coliseum, about 2.6 km off runway 22 at 2.7 km. East of the field. Modelled 2026-12-26 by `tools/site_t130.py`; not seen in the sim.
- [x] **T128 Whitemud Drive LRT bridge** and **W341 Whitemud / 66 Street**, one task. T128 is 53.4852, -113.4422, mapped deck about 67 m, one median pier. W341 is 53.4852, -113.4427, the road bridge it stands beside. W341 was left off the freeway list. Do not place the LRT span in empty air. Modelled 2026-12-26 by `tools/site_w341.py`; not seen in the sim.
- [x] **T134 Blackmud Creek LRT bridge**. 53.44545, -113.51715. Look 2, Where 3. Under construction. West of the 111 Street road bridges, profile within 300 mm of them. Those road bridges are Z408. Place the LRT span. If the sim has no creek crossing here, survey the road bridges before adding them; do not invent the span count.
- [x] **Z408 111 Street over Blackmud Creek**. 53.44536, -113.51671. Two decks, just east of T134. Modelled 2026-12-27 by `tools/site_z408.py`; not seen in the sim.
- [x] **H29 Henday at 111 Street**. 53.435, -113.514. Three lanes each way, west of the Blackmud arches. Modelled 2026-12-26 by `tools/site_h29.py`; not seen in the sim.
- [x] **H33 Henday / Wedgewood Creek**. 53.471, -113.647. Two three-lane Henday bridges, no cross road, about 2 km west of R298/R299. Modelled 2026-12-26 by `tools/site_h33.py`; not seen in the sim.
- [x] **H41 Henday / 137 Avenue**. 53.600, -113.632 and 53.602, -113.628. First ring bridges on a southeast line from CZVL. Modelled 2026-12-24 (`tools/site_h41.py`: Alberta 85085-1, -2; 85086-1, -2); see `reference/H41-henday-137-avenue/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H43 North Henday / Campbell Road**. 53.633, -113.566. Two lanes each way. A CZVL to CYED flight along the ring. Modelled 2026-12-24 (`tools/site_h43.py`: Alberta 85089-1; 85090-1, -2); see `reference/H43-henday-campbell-road/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **S106 Sherwood Park Freeway / Argyll Road**. 53.5160, -113.4311. The eastbound flyover near 67 Street. Modelled 2026-12-24 (`tools/site_s106.py`): Alberta 76097-2, four spans. Built (exit 0), not seen in the sim.
- [x] **S345 Sherwood Park Freeway / 34 Street and CN**. 53.5171, -113.3901. Split from S106 on 2026-12-24: 34 Street over the freeway, and the freeway over the CN Camrose Subdivision. Modelled 2026-12-24 (`tools/site_s345.py`): Alberta 76094-1, 76093-1 and -2. Built (exit 0), not seen in the sim.
- [x] **S344 CPKC over Sherwood Park Freeway**. 53.5148, -113.4248. A red girder railway bridge that was in no inventory. Modelled 2026-12-24 (`tools/site_s344.py`): Alberta 76096-1, four spans. Built (exit 0), not seen in the sim.
- [x] **Q94 QE2 / 50 Avenue and Black Gold Drive**. Map centre 53.261, -113.563. North deck crosses 50 Avenue at 53.265, -113.564. South deck crosses Black Gold Drive at 53.258, -113.562. **Q95 and Q93 are these two decks. Do not model them again from the cross list.** Modelled 2026-12-26 by `tools/site_q94.py`; not seen in the sim.
- [ ] **Q98 QE2 / Leduc rail line**. 53.380, -113.520. The freeway bridge between CYEG and the ring. No cross road. **Not built (2026-12-26):** this is a buried 1936 frame with no parapets, so nothing shows from the air. It crosses Blackmud Creek, not a rail line.

Footbridges. Thin decks. Do them after the road spans in the same valley, not before.

- [x] **R303 Hawrelak / Buena Vista footbridge**. 53.523, -113.547. Look 2, Where 3. Central valley, west of the High Level, in the runway 34 picture only as a line on the water. Modelled 2026-12-26 by `tools/site_r303.py`; not seen in the sim.
- [x] **R300 Terwillegar Park footbridge**. 53.481, -113.598. Look 3, Where 2. Southwest valley. Modelled 2026-12-26 by `tools/site_r300.py`; not seen in the sim.
- [x] **R301 Fort Edmonton footbridge**. 53.495, -113.590. Look 3, Where 2. Southwest valley, by Fort Edmonton. Modelled 2026-12-26 by `tools/site_r301.py`; not seen in the sim.
- [x] **R313 Capilano footbridge**. 53.563, -113.419. Look 2, Where 2. Modelled 2026-12-26 by `tools/site_r313.py`; not seen in the sim.
- [x] **R314 Ainsworth Dyer footbridge**. 53.554, -113.398. Look 2, Where 2. Modelled 2026-12-26 by `tools/site_r314.py`; not seen in the sim.
- [x] **R315 Rundle Park footbridge**. 53.563, -113.379. Look 2, Where 2. Modelled 2026-12-26 by `tools/site_r315.py`; not seen in the sim.
- [x] **R321 Highway 15, Fort Saskatchewan**. 53.706, -113.235. Look 2, Where 2. The 1957 span and the 2022 twin, on Manning Drive toward CFB6. Do both spans. Not M112, which is the 99 Avenue overpass in town. Modelled 2026-12-14 (`tools/site_r321.py`): Alberta 74452-1 to -3, the 1957 deck truss, the 2022 girder twin and the 2023 path hung under it; see `reference/R321-highway-15-fort-saskatchewan/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [ ] **R320 Beaver Hills footbridge**. 53.628, -113.322. Look 2, Where 1. East of the Henday, opened August 2025.
- [x] **R297 Devon Bridge**. 53.370, -113.752. Look 2, Where 1. Highway 60 twin, upstream of the city. Modelled 2026-12-26 by `tools/site_r297.py`; not seen in the sim.
- [x] **R322 CN bridge west of Scotford**. 53.761, -113.171. Look 2, Where 1. Late 1980s, on CN's relocated line. Modelled 2026-12-24 (`tools/site_r322.py`): six plate-girder spans of 46.8 m on five concrete piers; see `reference/R322-cn-scotford/HANDOFF-T2.md`. Not seen in the sim.

## 6. Every other excluded bridge

Look 1. Where 2 if the road is still a line between the six fields or just beyond a field. Where 1 if it is only there for a flight that keeps going. One shared overpass, after section 5. Do not reopen the inventory and do not promote one of these on silhouette. The Yellowhead exchanges are not in this section: they are on the helicopter route and the VFR chart, and they are in section 3. Centres are the plotted deck centres.

A few names in the cross tables already have a box above. They are repeated here so a later session does not model them twice. These lines are not boxes.

- H37 Henday / 87 Avenue — with T131 (built with T132, 2026-12-21)
- H53 Henday / Whitemud east — section 4
- W337 Fox Drive, Campbell Bridge — with R302 (built with R302, Tier 2)
- W340 Whitemud / Calgary Trail — section 4
- W341 Whitemud / 66 Street — with T128
- W343 Whitemud / 17 Street — with H53, modelled 2026-12-24
- S104 SPF / 82 Avenue and Argyll — section 4
- G116, G117, Z125, G119, G347, C120, C121, C122, C123 — with R304 or R312
- G118 Stony Plain Road at Groat — demolished, replaced by T133
- Q93 and Q95 — the two decks of Q94
- Y65, Y67, Y68, Y70, Y71, Y75, Y76, Y77, Y79, Y81, Y82, Y83, Y84, Y85, Y69, Y72, Y73, Y78, Y74 — section 3
- Y86 Bremner Cloverleaf — section 2
- H38 Henday / Stony Plain Road — with H39, modelled 2026-12-23
- H39 Henday / Yellowhead west — section 2
- H52 Sherwood Park Cloverleaf — section 2
- R316, R317, R318 — section 2, the Bridges checkpoint

### Henday diamonds, Where 2

- [x] **H31 Terwillegar Drive**. 53.4442, -113.6002. Exit 8. The rest of Terwillegar Drive is still traffic lights. Modelled 2026-12-26 by `tools/site_h31.py`; not seen in the sim.
- [x] **H32 184 Street**. 53.4666, -113.6311. Signed Cameron Heights Drive / Maskêkosihk Trail. Modelled 2026-12-26 by `tools/site_h32.py`; not seen in the sim.
- [x] **H34 Lessard Road**. 53.4800, -113.6584. Modelled 2026-12-26 by `tools/site_h34.py`; not seen in the sim.
- [x] **H35 Callingwood Road / 62 Avenue**. 53.4943, -113.6591. Modelled 2026-12-26 by `tools/site_h35.py`; not seen in the sim.
- [x] **H40 Ray Gibbon Drive**. 53.5914, -113.6462. Toward St. Albert, before H41. Modelled 2026-12-24 (`tools/site_h40.py`: Alberta 85084-1); see `reference/H40-henday-ray-gibbon-drive/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H348 Henday / 170 Street**. 53.6089, -113.6150. Between H41 and H42; no ramps. Added to the inventory and modelled 2026-12-25 (`tools/site_h348.py`: Alberta 85087-1); see `reference/H348-henday-170-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H42 St. Albert Trail**. 53.6169, -113.6004. Highway 2. Modelled 2026-12-24 (`tools/site_h42.py`: Alberta 85088-1); see `reference/H42-henday-st-albert-trail/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H44 127 Street**. 53.6390, -113.5453. Modelled 2026-12-24 (`tools/site_h44.py`: Alberta 85091-1); see `reference/H44-henday-127-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H350 Henday / 82 Street**. 53.6470, -113.4674. Between H45 and H46; no ramps. Added to the inventory and modelled 2026-12-25 (`tools/site_h350.py`: Alberta 85094-1, with its retaining walls); see `reference/H350-henday-82-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H46 66 Street**. 53.6465, -113.4390. Exit 43, between H45 and Manning Drive. Modelled 2026-12-24 (`tools/site_h46.py`: Alberta 85095-1); see `reference/H46-henday-66-street/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H48 153 Avenue**. 53.6173, -113.3593. Modelled 2026-12-24 (`tools/site_h48.py`: Alberta 85101-1); see `reference/H48-henday-153-avenue/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H49 130 Avenue**. 53.5873, -113.3453. Signed Aurum Road. Modelled 2026-12-24 (`tools/site_h49.py`: Alberta 85102-1); see `reference/H49-henday-aurum-road/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H51 Baseline Road / 101 Avenue**. 53.5404, -113.3426. Modelled 2026-12-24 (`tools/site_h51.py`: Alberta 77556-5 to -7); see `reference/H51-henday-baseline-road/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H55 17 Street**. 53.4385, -113.3691. South ring. Not W343 and not S107. Modelled 2026-12-26 by `tools/site_h55.py`; not seen in the sim.
- [x] **H56 50 Street**. 53.4356, -113.4180. South ring. Not W342 and not S105. Modelled 2026-12-26 by `tools/site_h56.py`; not seen in the sim.
- [x] **H57 91 Street**. 53.4375, -113.4668. Just east of H27. Modelled 2026-12-26 by `tools/site_h57.py`; not seen in the sim.
- [x] **H281 34 Avenue**. 53.4652, -113.3448. East ring, between H54 and H53. Alberta 85072-1 (2007, two spans). Modelled 2026-12-24 (`tools/site_h281.py`); see `reference/H281-henday-34-avenue/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H282 Petroleum Way**. 53.5589, -113.3446. East ring, just south of H50 and not part of it. Not a diamond: the Henday carriageways and the Highway 16 W-S ramp cross Petroleum Way on three one-span decks, Alberta 77416-2, -3 and -4 (2016). Modelled 2026-12-23 (`tools/site_h282.py`), see `reference/H282-petroleum-way/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **H283 34 Street**. 53.4352, -113.3943. South ring, between H55 and H56. Alberta 85069-1 (2007, two spans). Modelled 2026-12-26 by `tools/site_h283.py`; not seen in the sim.

Not plotted, so there is nothing to place: Rabbit Hill Road (Henday exit 6; the deck was not in the map boxes), 135 Street (right-in/right-out), and the old right-in/right-out connections at 119 Street, 127 Street on the southwest, and 109/111 Avenue.

### Whitemud, Where 2

- [x] **W333 178 Street**. 53.5121, -113.6300. Modelled 2026-12-26 by `tools/site_w333.py`; not seen in the sim.
- [x] **W334 170 Street**. 53.5122, -113.6153. Modelled 2026-12-26 by `tools/site_w334.py`; not seen in the sim.
- [x] **W335 159 Street**. 53.5119, -113.5967. Modelled 2026-12-26 by `tools/site_w335.py`; not seen in the sim.
- [x] **W336 156 Street**. 53.5121, -113.5904. Modelled 2026-12-26 by `tools/site_w336.py`; not seen in the sim.
- [x] **W338 53 Avenue**. 53.4904, -113.5720. South of Quesnell. Modelled 2026-12-26 by `tools/site_w338.py`; not seen in the sim.
- [x] **W342 50 Street**. 53.4873, -113.4182. Modelled 2026-12-26 by `tools/site_w342.py`; not seen in the sim.

### QE2 between the airport and the ring, and just south of CYEG, Where 2

- [x] **Q97 Highway 19**. 53.3379, -113.5489. Highway 19 is the bridge. Highway 628 is the same interchange east of the QE2. Not Q96. Modelled 2026-12-26 by `tools/site_q97.py`; not seen in the sim.
- [x] **Q99 41 Avenue SW**. 53.3963, -113.5122. North of Q98. Modelled 2026-12-26 by `tools/site_q99.py`; not seen in the sim.
- [x] **Q100 Ellerslie Road**. 53.4248, -113.4931. A second Ellerslie bridge just west is the creek, not the highway. Do not add that creek span from this line. Modelled 2026-12-26 by `tools/site_q100.py`; not seen in the sim.
- [x] **Q101 23 Avenue**. 53.4535, -113.4922. Modelled 2026-12-26 by `tools/site_q101.py`; not seen in the sim.

### Sherwood Park Freeway and the Yellowhead just east of the river, Where 2

- [x] **S105 50 Street**. 53.5143, -113.4185. Modelled 2026-12-24 (`tools/site_s105.py`): Alberta 76095-1, two spans. Built (exit 0), not seen in the sim.
- [x] **S107 17 Street**. 53.5172, -113.3691. Not H55 and not W343. Modelled 2026-12-24 (`tools/site_s107.py`): Alberta 76092-2 and -4, with the path. Built (exit 0), not seen in the sim.
- [x] **Z126 50 Street rail overpass**. 53.5181, -113.4184. The tagged 50 Street bridge just north of the freeway. Not a second rail deck. Modelled 2026-12-24 (`tools/site_z126.py`): the 2024 and 2025 twin overpasses over the CPKC tracks and 82 Avenue; levels are designed, not surveyed. Built (exit 0), not seen in the sim.
- [x] **L113 Highway 14 / Highway 21**. 53.4468, -113.2461. Highway 21 is the bridge. Modelled 2026-12-14 (`tools/site_l113.py`): Alberta 77126-1, two 36.6 m FC spans on a wall pier, one deck drawn as two halves; see `reference/L113-highway-14-highway-21/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **M112 Highway 15 / 99 Avenue**. 53.7022, -113.2270. Fort Saskatchewan. Not R321. Modelled 2026-12-15 (`tools/site_m112.py`): Alberta 77530-1 and -2, the two one-way 99 Avenue decks, and the 1957 trail bridge 74540-1; see `reference/M112-highway-15-99-avenue/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **D114 Highway 28 / 195 Avenue**. 53.6579, -113.4986. 195 Avenue over Highway 28 on 97 Street, south of CYED. Modelled 2026-12-24 (`tools/site_d114.py`: Alberta 85103-1); see `reference/D114-highway-28-195-avenue/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

- [x] **R323 Vinca Bridge**, Highway 38 southeast of Redwater (1967). 53.888, -112.974. Look 1, Where 2. Highway 38 runs north from the Edmonton side to Redwater, about 18 km north of CFB6 at 53.728, -113.087, so it is a line just beyond a field. Modelled 2026-12-21, out of order at William's request (`tools/site_r323.py`): Alberta 74233-1, five spans on two sea-green plate girders and flared wall piers; see `reference/R323-vinca/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.

### Only if the flight keeps going, Where 1

Highway 16 and 16A west of the Henday, then the crossings past Namao, Leduc, and Gibbons.

- [x] **Y64 Highway 16 / Winterburn Road**. 53.5703, -113.6891. Modelled 2026-12-26 by `tools/site_y64.py`; not seen in the sim.
- [x] **A111 Highway 16A / Winterburn Road**. 53.5412, -113.6887. Modelled 2026-12-26 by `tools/site_a111.py`; not seen in the sim.
- [x] **Y63 Highway 16 / Highway 60**. 53.5699, -113.7633. Modelled 2026-12-26 by `tools/site_y63.py`; not seen in the sim.
- [x] **A110 Highway 16A / Highway 60**. 53.5413, -113.7626. Modelled 2026-12-26 by `tools/site_a110.py`; not seen in the sim.
- [x] **Y62 Highway 16 / Highway 44**. 53.5703, -113.8091. Highway 44 is the bridge. Modelled 2026-12-26 by `tools/site_y62.py`; not seen in the sim.
- [x] **A109 Highway 16A rail crossing**. 53.5434, -113.8347. On the Edson Subdivision. Modelled 2026-12-26 by `tools/site_a109.py`; not seen in the sim.
- [x] **Y61 Highway 16 / Century Road**. 53.5698, -113.8854. Modelled 2026-12-26 by `tools/site_y61.py`; not seen in the sim.
- [x] **Y60 Highway 16 / Jennifer Heil Way**. 53.5696, -113.9338. Campsite Road is the same interchange. Modelled 2026-12-26 by `tools/site_y60.py`; not seen in the sim.
- [x] **Y59 Highway 16 / Highway 779**. 53.5696, -114.0003. Signed 779, not 775. Modelled 2026-12-26 by `tools/site_y59.py`; not seen in the sim.
- [x] **A108 Highway 16A / Highway 779**. 53.5413, -114.0019. 48 Street. Modelled 2026-12-26 by `tools/site_a108.py`; not seen in the sim.
- [x] **Y58 Highway 16 / Highway 43**. 53.5702, -114.2214. West of Stony Plain. Modelled 2026-12-26 by `tools/site_y58.py`; not seen in the sim.
- [x] **Q102 Highway 2 / Highway 37**. 53.7162, -113.6400. Highway 37 is the bridge. Corrected 2026-12-24: the old point (53.7159, -113.5533) is the Sturgeon River bridge, Q346. Modelled 2026-12-24 (`tools/site_q102.py`: Alberta 79464-1); see `reference/Q102-highway-2-highway-37/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Q346 Highway 37 / Sturgeon River**. 53.7159, -113.5533. West of Namao. Modelled 2026-12-24 (`tools/site_q346.py`: Alberta 876-1); see `reference/Q346-highway-37-sturgeon-river/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Q103 Highway 2 / Highway 642**. 53.8018, -113.6612. West of Morinville. Highway 2 is the bridge, over 100 Avenue. Modelled 2026-12-24 (`tools/site_q103.py`: Alberta 76102-1, -2); see `reference/Q103-highway-2-highway-642/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Q349 Highway 2 / CN, Morinville**. 53.7965, -113.6612. A pair over the Westlock Subdivision, 0.6 km south of Q103. Added to the inventory and modelled 2026-12-25 (`tools/site_q349.py`: Alberta 76054-2, -3); the northbound bridge dates from 2024. See `reference/Q349-highway-2-cn-morinville/HANDOFF-T2.md`. Built (exit 0), not seen in the sim.
- [x] **Q92 Highway 2 / Township Road 490**. 53.1922, -113.5982. South of Leduc. Modelled 2026-12-26 by `tools/site_q92.py`; not seen in the sim.
- [x] **D115 Highway 28 / Highway 28A**. 53.8443, -113.3220. North of Gibbons. Northbound flyover at the trumpet. The southbound loop is the other bridge a few metres away; do both if this box is ever opened. They are one structure (Alberta 76625-1). Modelled 2026-12-24 (`tools/site_d115.py`); see `reference/D115-highway-28-28a/HANDOFF-T2.md`. Not seen in the sim.
- [x] **Y87 Highway 16 / Highway 824**. 53.5700, -113.1479. Range Road 222, east of CFB6. Modelled 2026-12-24 (`tools/site_y87.py`); see `reference/Y87-yellowhead-highway-824/HANDOFF-T2.md`. Not seen in the sim.

There is no separate Highway 16 / 16A interchange to add. The east end of 16A is H38, already with H39. The west end is Y58.

### North side, from the Alberta list, not scored

Added 2026-12-25 from the in-service "major bridge" entries of the Alberta export between the Yellowhead and Gibbons (codes 351 to 377). Centres are Alberta's, not surveyed. Look and Where have not been scored. The Alberta list puts five more in-service bridges under 20 m long in this area. They are left out as too small to see: 75691-2, 85147-2, 85294-1, 85322-1 and 85415-1.

Highways outside the ring:

- [x] **M351 Highway 15 over CN**. 53.6529, -113.3808. Alberta 76805-1, -2 (1971). Two bridges on Manning Drive, just outside the Henday. Modelled 2026-12-26 by `tools/site_m351.py`; not seen in the sim.
- [x] **M352 CN over Highway 15**. 53.7107, -113.2422. Alberta 76701-1 (1967). Southwest of Fort Saskatchewan. Modelled 2026-12-26 by `tools/site_m352.py`; not seen in the sim.
- [x] **Q353 CN over Highway 37**. 53.7149, -113.5580. Alberta 76895-1 (1912). 0.3 km west of Q346. Modelled 2026-12-26 by `tools/site_q353.py`; not seen in the sim.
- [x] **D354 CN over Highway 28A, Gibbons**. 53.8376, -113.3221. Alberta 76398-1 (1973). South of D115. Modelled 2026-12-26 by `tools/site_d354.py`; not seen in the sim.
- [x] **L355 Highway 21 over CP**. 53.6046, -113.2456. Alberta 79441-1, -2 (1982 and 1983). Two bridges at Akenside. Modelled 2026-12-26 by `tools/site_l355.py`; not seen in the sim.
- [x] **D356 Highway 643 / Sturgeon River**. 53.8329, -113.2828. Alberta 8641-1 (1967). 3 km east of Gibbons. Modelled 2026-12-26 by `tools/site_d356.py`; not seen in the sim.
- [x] **D357 Highway 825 / Sturgeon River**. 53.7872, -113.2232. Alberta 2301-2 (2022). 14 km southeast of Gibbons. Modelled 2026-12-26 by `tools/site_d357.py`; not seen in the sim.

St. Albert:

- [x] **Q358 St. Albert Trail / Sturgeon River**. 53.6368, -113.6237. Alberta 72954-1 (1982). Highway 2. Modelled 2026-12-26 by `tools/site_q358.py`; not seen in the sim.
- [x] **Q359 St. Albert Trail / Sir Winston Churchill Avenue**. 53.6321, -113.6222. Alberta 75215-1 (1982). Highway 2 is the bridge. Modelled 2026-12-26 by `tools/site_q359.py`; not seen in the sim.
- [x] **Q360 Footbridge over Highway 2, St. Albert**. 53.6427, -113.6258. Alberta 85296-1 (1971). 156 m long. Modelled 2026-12-26 by `tools/site_q360.py`; not seen in the sim.
- [x] **Z361 Ray Gibbon Drive / Sturgeon River**. 53.6197, -113.6569. Alberta 79146-1, -2 (2008 and 2022). Two bridges. Modelled 2026-12-26 by `tools/site_z361.py`; not seen in the sim.
- [x] **Z362 Boudreau Road / Sturgeon River**. 53.6473, -113.6135. Alberta 79201-1, -2 (1981). Two bridges. Modelled 2026-12-26 by `tools/site_z362.py`; not seen in the sim.
- [x] **Z363 Children's Bridge**. 53.6320, -113.6319. Alberta 78065-1 (1980). Footbridge over the Sturgeon River. Modelled 2026-12-26 by `tools/site_z363.py`; not seen in the sim.
- [x] **Z364 Berrymore footbridge**. 53.6416, -113.6197. Alberta 85292-1 (1982). Over the Sturgeon River. Modelled 2026-12-26 by `tools/site_z364.py`; not seen in the sim.
- [x] **Z365 Braeside Ravine footbridge**. 53.6418, -113.6089. Alberta 85293-1 (1974). Over the Sturgeon River. Modelled 2026-12-26 by `tools/site_z365.py`; not seen in the sim.
- [x] **Z366 Otter Crescent footbridge**. 53.6518, -113.6043. Alberta 85295-1 (1998). Over the Sturgeon River. Modelled 2026-12-26 by `tools/site_z366.py`; not seen in the sim.

North Edmonton, inside the ring:

- [x] **Z367 CN over Victoria Trail**. 53.5760, -113.3829. Alberta 79232-1 (1981). Just north of Y81. Modelled 2026-12-26 by `tools/site_z367.py`; not seen in the sim.
- [x] **Z368 Victoria Trail / Kennedale Ravine**. 53.5855, -113.3841. Alberta 79326-1 (1981). 103 m long. Modelled 2026-12-26 by `tools/site_z368.py`; not seen in the sim.
- [x] **Z369 137 Avenue over CN and LRT**. 53.5979, -113.4185. Alberta 79482-1 (1983). Modelled 2026-12-26 by `tools/site_z369.py`; not seen in the sim.
- [x] **Z370 50 Street over CN and LRT**. 53.5998, -113.4140. Alberta 79645-1 (1983). Modelled 2026-12-26 by `tools/site_z370.py`; not seen in the sim.
- [x] **Z371 CN over Fort Road**. 53.5835, -113.4466. Alberta 79673-1, -2 (1922 and 1990). Two bridges. Modelled 2026-12-26 by `tools/site_z371.py`; not seen in the sim.
- [x] **Z372 CN over the LRT**. 53.5849, -113.4380. Alberta 82223-1 (1990). The East Junction line; Alberta's own point (53.5835, -113.4409) is 215 m off. Modelled 2026-12-26 by `tools/site_z372.py`; not seen in the sim.
- [x] **Z373 CN over 66 Street**. 53.5835, -113.4429. Alberta 82249-1, -2 (1912 and 1990). Two bridges side by side (OSM); both of Alberta's points are off. Modelled 2026-12-26 by `tools/site_z373.py`; not seen in the sim.
- [x] **Z374 CN over 82 Street**. 53.5836, -113.4672. Alberta 82240-1 (1966). Just north of Y76. Modelled 2026-12-26 by `tools/site_z374.py`; not seen in the sim.
- [ ] **Z375 Trail bridge, Kernohan Ravine**. 53.5931, -113.3800. Alberta 82072-1 (1964). **Not built (2026-12-27):** hidden under trees in the 2018 LiDAR; no deck to measure.
- [ ] **Z376 Trail bridge, Kennedale Ravine near 34 Street**. 53.5879, -113.3929. Alberta 82074-1 (1964). **Not built (2026-12-27):** hidden under trees in the 2018 LiDAR; no deck to measure.
- [x] **Z377 CN over 137 Avenue**. 53.5996, -113.5653. Alberta 85307-1 (2010). West of 142 Street. Modelled 2026-12-26 by `tools/site_z377.py`; not seen in the sim.

East of Sherwood Park, on the CN line to Tofield (added 2026-12-27 at William's request, not scored):

- [x] **L416 CN over Highway 21**. 53.5655, -113.2468. Alberta 77780-1 (1980). Modelled 2026-12-27 by `tools/site_l416.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z417 CN over Range Road 225**. 53.5540, -113.2225. No Alberta record. Modelled 2026-12-27 by `tools/site_z417.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z418 CN over Township Road 530**. 53.5415, -113.1314. No Alberta record. Modelled 2026-12-27 by `tools/site_z418.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z419 Main Street, Ardrossan**. 53.5528, -113.1407. Alberta 07859-2 (2025). Modelled 2026-12-27 by `tools/site_z419.py`; compiled 2026-12-27, not seen in the sim.

Along the railway lines to Tofield, Fort Saskatchewan, Highway 16 and Camrose (added 2026-12-27 at William's request, not scored):

- [x] **Y420 CN over Highway 16, Bremner**. 53.5705, -113.2561. Alberta 73615-1 (1967). Modelled 2026-12-27 by `tools/site_y420.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z421 CN yard over 97 Street**. 53.5836, -113.4920. Alberta 74850-1, 82076-1, 82076-2 (1957, 1981). Modelled 2026-12-27 by `tools/site_z421.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z422 Range Road 231 over CN**. 53.5745, -113.2686. Alberta 85425-1 (2024). Modelled 2026-12-27 by `tools/site_z422.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z423 Range Road 224 over CN**. 53.5555, -113.1970. Alberta 72009-1 (1934). Modelled 2026-12-27 by `tools/site_z423.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z424 Baseline Road over CN**. 53.5411, -113.3803. Alberta 77288-1, 78595-1 (1979). Modelled 2026-12-27 by `tools/site_z424.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z425 CN bridge east of Fort Saskatchewan**. 53.7659, -113.0730. No Alberta record. Modelled 2026-12-27 by `tools/site_z425.py`; compiled 2026-12-27, not seen in the sim.
- [x] **M427 Highway 15 and CN over Beaverhill Creek**. 53.6825, -112.5850. Alberta 73772-1 (the road) (1998). Modelled 2026-12-27 by `tools/site_m427.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z428 CN over Irvine Creek**. 53.3717, -113.2867. No Alberta record. Modelled 2026-12-27 by `tools/site_z428.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z429 CN bridge northwest of Camrose**. 53.0712, -112.8644. No Alberta record. Modelled 2026-12-27 by `tools/site_z429.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z430 CN bridge north of Camrose**. 53.0604, -112.8363. No Alberta record. Modelled 2026-12-27 by `tools/site_z430.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z431 CN over 48 Avenue, Camrose**. 53.0180, -112.8122. Alberta 78719-1 (1980). Modelled 2026-12-27 by `tools/site_z431.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z432 CN over 50 Street, Camrose**. 53.0077, -112.8221. Alberta 73911-1 (1911). Modelled 2026-12-27 by `tools/site_z432.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z433 Camrose Drive over CN, and the CN trestle**. 52.9985, -112.8327. Alberta 80600-1 (1985). Modelled 2026-12-27 by `tools/site_z433.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z434 CN over Stoney Creek, Camrose 1**. 52.9900, -112.8371. No Alberta record. Modelled 2026-12-27 by `tools/site_z434.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z435 CN over Stoney Creek, Camrose 2**. 52.9864, -112.8392. No Alberta record. Modelled 2026-12-27 by `tools/site_z435.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z436 CN over Stoney Creek, Camrose 3**. 52.9718, -112.8499. No Alberta record. Modelled 2026-12-27 by `tools/site_z436.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z437 CN over Stoney Creek, Camrose 4**. 52.9658, -112.8563. No Alberta record. Modelled 2026-12-27 by `tools/site_z437.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z438 CN over Stoney Creek, Camrose 5**. 52.9597, -112.8586. No Alberta record. Modelled 2026-12-27 by `tools/site_z438.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z439 CN over Stoney Creek, Camrose 6**. 52.9560, -112.8642. No Alberta record. Modelled 2026-12-27 by `tools/site_z439.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z440 CPKC bridge at Gwynne, west**. 52.9866, -113.2186. No Alberta record. Modelled 2026-12-27 by `tools/site_z440.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z441 CPKC bridge at Gwynne, east**. 52.9856, -113.2088. No Alberta record. Modelled 2026-12-27 by `tools/site_z441.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z442 Highway 13 over CPKC, Bittern Lake**. 53.0058, -113.0679. Alberta 76720-1 (1977). Modelled 2026-12-27 by `tools/site_z442.py`; compiled 2026-12-27, not seen in the sim.

Along the railway lines south to Wetaskiwin, southwest to Breton and west to Seba Beach, and three near Edmonton (added 2026-12-27 at William's request, not scored):

- [x] **Z443 CPKC over 63 Avenue**. 53.4999, -113.4914. Alberta 76852-1, 76852-2 (1969). Modelled 2026-12-27 by `tools/site_z443.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z444 CPKC over 13 Avenue**. 53.4414, -113.4862. Alberta 85134-1 (2003). Modelled 2026-12-27 by `tools/site_z444.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z445 CPKC over Blackmud Creek**. 53.3796, -113.5192. No Alberta record. Modelled 2026-12-27 by `tools/site_z445.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z446 CPKC over Pipestone Creek, Millet**. 53.0792, -113.4655. No Alberta record. Modelled 2026-12-27 by `tools/site_z446.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z447 CPKC over Bigstone Creek**. 53.0385, -113.4357. No Alberta record. Modelled 2026-12-27 by `tools/site_z447.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z448 Highway 13 over CPKC, Wetaskiwin**. 52.9889, -113.3815. Alberta 76719-1 (1980). Modelled 2026-12-27 by `tools/site_z448.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z449 CPKC over Whitemud Creek**. 53.2577, -113.6498. No Alberta record. Modelled 2026-12-27 by `tools/site_z449.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z450 CPKC bridge east of Calmar**. 53.2577, -113.6679. No Alberta record. Modelled 2026-12-27 by `tools/site_z450.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z451 CPKC over Conjuring Creek**. 53.2575, -113.8277. No Alberta record. Modelled 2026-12-27 by `tools/site_z451.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z452 CPKC bridge west of Calmar**. 53.2575, -113.8361. No Alberta record. Modelled 2026-12-27 by `tools/site_z452.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z454 Former railway bridge at Sunnybrook Creek**. 53.1828, -114.2396. No Alberta record. Modelled 2026-12-27 by `tools/site_z454.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z455 Former railway bridge near Breton**. 53.1555, -114.4103. No Alberta record. Modelled 2026-12-27 by `tools/site_z455.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z456 CN over 127 Street**. 53.5836, -113.5412. Alberta 75375-1 (1961). Modelled 2026-12-27 by `tools/site_z456.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z457 CN over St. Albert Trail**. 53.5836, -113.5589. Alberta 76225-1 (1965). Modelled 2026-12-27 by `tools/site_z457.py`; compiled 2026-12-27, not seen in the sim.
- [x] **H458 CN over Anthony Henday Drive**. 53.5652, -113.6606. Alberta 85050-1 (1998). Modelled 2026-12-27 by `tools/site_h458.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z459 Highway 770 over CN, Carvel**. 53.5298, -114.2193. Alberta 76913-1 (1973). Modelled 2026-12-27 by `tools/site_z459.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z460 CN over Mink Creek**. 53.5265, -114.3626. No Alberta record. Modelled 2026-12-27 by `tools/site_z460.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z461 CN bridge at Wabamun, east**. 53.5533, -114.4512. No Alberta record. Modelled 2026-12-27 by `tools/site_z461.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z462 CN bridge at Wabamun, west**. 53.5552, -114.4539. No Alberta record. Modelled 2026-12-27 by `tools/site_z462.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z463 CN at 51 Avenue, Wabamun**. 53.5567, -114.4848. No Alberta record. Modelled 2026-12-27 by `tools/site_z463.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z464 CN Sundance Spur bridge**. 53.4948, -114.5326. No Alberta record. Modelled 2026-12-27 by `tools/site_z464.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z465 Highway 759 over CN, Seba Beach**. 53.5777, -114.7386. Alberta 76128-1 (1968). Modelled 2026-12-27 by `tools/site_z465.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z466 CN over the Sturgeon River, Villeneuve**. 53.6576, -113.7618. Alberta 79008-1 (1980). Modelled 2026-12-27 by `tools/site_z466.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z467 CN bridge in St. Albert**. 53.6128, -113.6422. No Alberta record. Modelled 2026-12-27 by `tools/site_z467.py`; compiled 2026-12-27, not seen in the sim.
- [x] **Z468 Baseline Road over CPKC**. 53.5412, -113.3734. Alberta 77289-1 (1979). Modelled 2026-12-27 by `tools/site_z468.py`; compiled 2026-12-27, not seen in the sim.

North, northwest and northeast of Edmonton (added 2026-12-28 at William's request, not scored):

- [x] **Z469 CN over Township Road 542A**. 53.6706, -113.5707. No Alberta record. Modelled 2026-12-28 by `tools/site_z469.py`; not compiled, not seen in the sim.
- [x] **Z470 CN trestle west of Crozier Avenue**. 53.6842, -113.5409. No Alberta record. Modelled 2026-12-28 by `tools/site_z470.py`; not compiled, not seen in the sim.
- [x] **Z471 CN over Crozier Avenue**. 53.6870, -113.5330. No Alberta record. Modelled 2026-12-28 by `tools/site_z471.py`; not compiled, not seen in the sim.
- [x] **Z472 CN over the Sturgeon River, Trestle Ridge**. 53.7014, -113.5367. No Alberta record. Modelled 2026-12-28 by `tools/site_z472.py`; not compiled, not seen in the sim.
- [x] **Z473 CPKC over Pointe-aux-Pins Creek**. 53.6163, -113.2302. No Alberta record. Modelled 2026-12-28 by `tools/site_z473.py`; not compiled, not seen in the sim.
- [x] **Z474 CPKC over Ross Creek**. 53.6768, -113.1313. No Alberta record. Modelled 2026-12-28 by `tools/site_z474.py`; not compiled, not seen in the sim.
- [x] **Z475 CN industrial spur bridge, Fort Saskatchewan**. 53.7164, -113.1891. No Alberta record. Modelled 2026-12-28 by `tools/site_z475.py`; not compiled, not seen in the sim.
- [x] **Z476 CN over the Sturgeon River, Gibbons**. 53.8510, -113.3014. No Alberta record. Modelled 2026-12-28 by `tools/site_z476.py`; not compiled, not seen in the sim.
- [x] **Z477 CN over Township Road 564**. 53.8618, -113.3048. No Alberta record. Modelled 2026-12-28 by `tools/site_z477.py`; not compiled, not seen in the sim.
- [x] **Z478 CN over the Redwater River, south**. 53.9775, -113.1223. No Alberta record. Modelled 2026-12-28 by `tools/site_z478.py`; not compiled, not seen in the sim.
- [x] **Z479 CN over the Redwater River, north**. 53.9802, -113.1229. No Alberta record. Modelled 2026-12-28 by `tools/site_z479.py`; not compiled, not seen in the sim.
- [x] **Z480 CN Athabasca Spur bridge**. 53.8739, -113.6384. No Alberta record. Modelled 2026-12-28 by `tools/site_z480.py`; not compiled, not seen in the sim.
- [x] **Z481 CN bridge near Bruderheim, east**. 53.7683, -112.8140. No Alberta record. Modelled 2026-12-28 by `tools/site_z481.py`; not compiled, not seen in the sim.
- [x] **Z482 CN bridge near Bruderheim, west**. 53.7711, -112.8214. No Alberta record. Modelled 2026-12-28 by `tools/site_z482.py`; not compiled, not seen in the sim.
- [x] **Z483 Highway 43 over CN, Onoway**. 53.7027, -114.2222. Alberta 77303-1, 77303-2 (1980). Modelled 2026-12-28 by `tools/site_z483.py`; not compiled, not seen in the sim.
- [x] **Z484 CN bridge east of Onoway, west**. 53.7087, -114.0429. No Alberta record. Modelled 2026-12-28 by `tools/site_z484.py`; not compiled, not seen in the sim.
- [x] **Z485 CN over Kilini Creek**. 53.6994, -114.1233. No Alberta record. Modelled 2026-12-28 by `tools/site_z485.py`; not compiled, not seen in the sim.
- [x] **Z486 CN over the Sturgeon River, Gunn**. 53.7171, -114.2834. No Alberta record. Modelled 2026-12-28 by `tools/site_z486.py`; not compiled, not seen in the sim.
- [x] **Z487 CN bridge east of Onoway, east**. 53.7081, -113.9719. No Alberta record. Modelled 2026-12-28 by `tools/site_z487.py`; not compiled, not seen in the sim.
- [x] **Z488 CN bridge west of Onoway**. 53.7040, -114.2421. No Alberta record. Modelled 2026-12-28 by `tools/site_z488.py`; not compiled, not seen in the sim.
- [x] **Z489 CN bridge beside Highway 43, Cherhill**. 53.8249, -114.7110. No Alberta record. Modelled 2026-12-28 by `tools/site_z489.py`; not compiled, not seen in the sim.
- [x] **Z490 CN over the Pembina River, Sangudo**. 53.8882, -114.9159. No Alberta record. Modelled 2026-12-28 by `tools/site_z490.py`; not compiled, not seen in the sim.
- [x] **Z491 CN trestle west of Sangudo 1**. 53.8874, -114.9277. No Alberta record. Modelled 2026-12-28 by `tools/site_z491.py`; not compiled, not seen in the sim.
- [x] **Z492 CN trestle west of Sangudo 2**. 53.8880, -114.9355. No Alberta record. Modelled 2026-12-28 by `tools/site_z492.py`; not compiled, not seen in the sim.
- [x] **Z493 CN bridge west of Sangudo 3**. 53.8876, -114.9486. No Alberta record. Modelled 2026-12-28 by `tools/site_z493.py`; not compiled, not seen in the sim.
- [x] **Z494 CN bridge west of Sangudo 4**. 53.8863, -114.9641. No Alberta record. Modelled 2026-12-28 by `tools/site_z494.py`; not compiled, not seen in the sim.
- [x] **Z495 CN bridge west of Sangudo 5**. 53.8879, -114.9731. No Alberta record. Modelled 2026-12-28 by `tools/site_z495.py`; not compiled, not seen in the sim.
- [x] **Z496 Rochfort Bridge**. 53.9039, -115.0205. Alberta 74270-1 (1954). Modelled 2026-12-28 by `tools/site_z496.py`; not compiled, not seen in the sim.
- [x] **Z497 CN trestle east of Mayerthorpe**. 53.9375, -115.0777. No Alberta record. Modelled 2026-12-28 by `tools/site_z497.py`; not compiled, not seen in the sim.
- [x] **Z498 CN over Range Road 83, Mayerthorpe**. 53.9476, -115.1175. No Alberta record. Modelled 2026-12-28 by `tools/site_z498.py`; not compiled, not seen in the sim.
- [x] **Z499 CN over the Little Paddle River, Mayerthorpe**. 53.9598, -115.1508. No Alberta record. Modelled 2026-12-28 by `tools/site_z499.py`; not compiled, not seen in the sim.
- [x] **Z500 CN bridge northwest of Mayerthorpe**. 54.0213, -115.2477. No Alberta record. Modelled 2026-12-28 by `tools/site_z500.py`; not compiled, not seen in the sim.
- [x] **Z501 CN trestle over Highway 16, Magnolia**. 53.5920, -114.8585. Alberta 74420-1 (1961). Modelled 2026-12-28 by `tools/site_z501.py`; not compiled, not seen in the sim.
- [x] **Z502 CN bridge east of Entwistle**. 53.5996, -114.9561. No Alberta record. Modelled 2026-12-28 by `tools/site_z502.py`; not compiled, not seen in the sim.
- [x] **Z503 CN over the Pembina River, Entwistle**. 53.5929, -115.0022. Alberta 02031-1 (1910). Modelled 2026-12-28 by `tools/site_z503.py`; not compiled, not seen in the sim.
- [x] **Z504 CN bridge at Lakeshore Road**. 53.5730, -114.6193. No Alberta record. Modelled 2026-12-28 by `tools/site_z504.py`; not compiled, not seen in the sim.
- [x] **Z505 CN bridge west of Wildwood**. 53.6055, -115.2703. No Alberta record. Modelled 2026-12-28 by `tools/site_z505.py`; not compiled, not seen in the sim.
- [x] **Z506 Highway 16A over CN, Entwistle**. 53.5913, -114.9901. Alberta 71352-1 (1986). Modelled 2026-12-28 by `tools/site_z506.py`; not compiled, not seen in the sim.
- [x] **Z507 Range Road 75A over CN, Evansburg**. 53.5949, -115.0214. Alberta 75994-1 (1965). Modelled 2026-12-28 by `tools/site_z507.py`; not compiled, not seen in the sim.

### Everything else within 75 km, and Highway 2 to Calgary, not scored

Added 2026-12-28. Built by `tools/plainbridge.py` from `tools/plain_bridges.json`; not compiled, not seen in the sim. What was left out, and why: [plain-bridges.md](plain-bridges.md).

- [x] **Z509 Highway 18 over Wabash Creek**. 54.1522, -113.9455. Alberta 1252-1.
- [x] **Z510 Township Road 600 over Namepi Creek**. 54.1515, -113.0288. Alberta 13360-1.
- [x] **Z511 Highway 18 over Tributary To Redwater River**. 54.1445, -113.5297. Alberta 13055-1.
- [x] **Z512 Lac La Biche Subdivision over Kennedy Creek**. 54.1272, -113.1234. No Alberta record.
- [x] **Z513 Range Road 272 over Wabash Creek**. 54.1022, -113.9509. Alberta 13646-1.
- [x] **Z514 Township Road 592 over Redwater River**. 54.0938, -113.5669. Alberta 1572-1.
- [x] **Z515 Township Road 592 over Redwater River**. 54.0942, -113.4750. Alberta 77302-1.
- [x] **Z516 Range Road 235 over Redwater River**. 54.0770, -113.4250. Alberta 78586-1.
- [x] **Z517 Range Road 234A over Redwater River**. 54.0768, -113.4065. Alberta 246-2.
- [x] **Z518 Range Road 233 over Redwater River**. 54.0757, -113.3749. Alberta 8787-1.
- [x] **Z519 Range Road 205 over Namepi Creek**. 54.0779, -112.9757. Alberta 70267-1.
- [x] **Z520 Township Road 590 over Redwater River**. 54.0651, -113.5793. Alberta 1993-1.
- [x] **Z521 Range Road 245 over Redwater River**. 54.0711, -113.5756. No Alberta record.
- [x] **Z522 Range Road 232 over Redwater River**. 54.0735, -113.3501. Alberta 8136-1.
- [x] **Z523 Township Road 590 over Redwater River**. 54.0651, -113.3224. Alberta 71584-2.
- [x] **Z524 Range Road 12 over Wabash Creek**. 54.0594, -114.0515. Alberta 72948-1.
- [x] **Z525 Range Road 251 over Redwater River**. 54.0568, -113.5953. Alberta 7106-1.
- [x] **Z526 Highway 28 over Namepi Creek**. 54.0615, -112.9591. Alberta 74397-1.
- [x] **Z527 Railway bridge over Namepi Creek**. 54.0553, -112.9575. No Alberta record.
- [x] **Z528 Victoria Trail over Waskatenau Creek**. 54.0623, -112.7733. Alberta 849-1.
- [x] **Z529 Range Road 252 over Redwater River**. 54.0508, -113.6197. Alberta 7105-1.
- [x] **Z530 Range Road 231 over Redwater River**. 54.0509, -113.2978. Alberta 9126-1.
- [x] **Z531 Railway bridge**. 54.0543, -112.9607. No Alberta record.
- [x] **Z532 Range Road 253 over Redwater River**. 54.0413, -113.6448. Alberta 7104-1.
- [x] **Z533 Range Road 230 over Redwater River**. 54.0414, -113.2731. Alberta 71253-1.
- [x] **Z534 Township Road 584 over Redwater River**. 54.0362, -113.2628. Alberta 7437-1.
- [x] **Z535 Range Road 225 over Redwater River**. 54.0314, -113.2483. Alberta 9124-1.
- [x] **Z536 Range Road 224 over Redwater River**. 54.0229, -113.2237. Alberta 7436-1.
- [x] **Z537 Range Road 223 over Redwater River**. 54.0129, -113.1988. Alberta 1830-1.
- [x] **Z538 Range Road 222 over Redwater River**. 54.0024, -113.1740. Alberta 1931-1.
- [x] **Z539 Highway 28 over Redwater River**. 53.9881, -113.1492. Alberta 7802-1.
- [x] **Z540 Highway 651 over MacDonald Creek**. 53.9778, -114.3245. Alberta 72807-1.
- [x] **Z541 Township Road 580 over Redwater River**. 53.9780, -113.1187. Alberta 2297-1.
- [x] **Z542 Range Road 215 over Redwater River**. 53.9687, -113.0998. Alberta 7442-1.
- [x] **Z543 Range Road 214 over Redwater River**. 53.9594, -113.0750. Alberta 1760-2.
- [x] **Z544 Range Road 212 over Redwater River**. 53.9244, -113.0254. Alberta 7503-1.
- [x] **Z545 Range Road 210C over Redwater River**. 53.8967, -112.9956. Alberta 839-2.
- [x] **Z546 Township Road 570 over Riviere Qui Barre**. 53.8904, -113.9812. Alberta 1596-1.
- [x] **Z547 Highway 38 over Beaverhill Creek**. 53.8892, -112.9500. Alberta 1766-1.
- [x] **Z548 Range Road 231A over Sturgeon River**. 53.8488, -113.2986. Alberta 879-1.
- [x] **Z549 Range Road 205 over Astotin Creek**. 53.8455, -112.9509. Alberta 74128-1.
- [x] **Z550 Range Road 204 over Beaverhill Creek**. 53.8479, -112.9262. Alberta 13042-1.
- [x] **Z551 50 Avenue over Sturgeon River**. 53.8299, -113.3348. Alberta 7429-1.
- [x] **Z552 Range Road 203 over Beaverhill Creek**. 53.8328, -112.9015. No Alberta record.
- [x] **Z553 Local road over Sturgeon River**. 53.8180, -113.3676. Alberta 274-1.
- [x] **Z554 Range Road 201 over Beaverhill Creek**. 53.8189, -112.8519. Alberta 438-1.
- [x] **Z555 Range Road 200 over Beaverhill Creek**. 53.8154, -112.8272. Alberta 9324-1.
- [x] **Z556 Range Road 195 over Beaverhill Creek**. 53.8108, -112.8024. Alberta 427-1.
- [x] **Z557 Range Road 194 over Beaverhill Creek**. 53.8051, -112.7776. Alberta 2156-1.
- [x] **Z558 Secondary Road 642 over Riviere Qui Barre**. 53.8034, -113.9232. Alberta 71146-1.
- [x] **Z559 Township Road 560 over Beaverhill Creek**. 53.8028, -112.7565. Alberta 129-1.
- [x] **Z560 Range Road 193 over Beaverhill Creek**. 53.8012, -112.7520. Alberta 322-1.
- [x] **Z561 Sunnyside Road over Sturgeon River**. 53.7814, -113.4216. Alberta 878-1.
- [x] **Z562 Range Road 241**. 53.7638, -113.4487. No Alberta record.
- [x] **Z563 Township Road 553 over Astotin Creek**. 53.7603, -113.0665. Alberta 112-1.
- [x] **Z564 Township Road 552 over Rivière Qui Barre**. 53.7452, -113.8708. Alberta 212-2.
- [x] **Z565 Township Road 552 over Sturgeon River**. 53.7454, -113.4655. Alberta 776-1.
- [x] **Z566 Township Road 552 over Beaverhill Creek**. 53.7452, -112.6821. Alberta 394-1.
- [x] **Z567 Range Road 25 over Sturgeon River**. 53.7437, -114.2743. Alberta 7486-1.
- [x] **Z568 Nikoodi Road over Sturgeon River**. 53.7294, -114.4798. Alberta 74225-1.
- [x] **Z569 Range Road 25 over Sturgeon River**. 53.7341, -114.2743. Alberta 7483-1.
- [x] **Z570 Range Road 21 over Sturgeon River**. 53.7262, -114.1754. Alberta 7484-1.
- [x] **Z571 Highway 37 over Toad Creek**. 53.7315, -114.1047. Alberta 101-1.
- [x] **Z572 Highway 37 over Sturgeon River**. 53.7271, -114.0413. Alberta 690-1.
- [x] **Z573 Range Road 274 over Sturgeon River**. 53.7251, -113.9673. Alberta 71684-1.
- [x] **Z574 Local road over Sturgeon River**. 53.7325, -113.5208. Alberta 593-1.
- [x] **Z575 Range Road 243 over Sturgeon River**. 53.7315, -113.4961. Alberta 570-1.
- [x] **Z576 Range Road 190 over Beaverhill Creek**. 53.7290, -112.6783. Alberta 74920-1.
- [x] **Z577 Highway 43 over Sturgeon River**. 53.7174, -114.2826. Alberta 72810-1, 72810-2.
- [x] **Z578 Township Road 550 over Sturgeon River**. 53.7168, -114.1485. Alberta 228-1.
- [x] **Z579 Range Road 15 over Sturgeon River**. 53.7185, -114.1258. Alberta 8817-1.
- [x] **Z580 Township Road 550A over Sturgeon River**. 53.7187, -114.1046. Alberta 2079-1.
- [x] **Z581 Range Road 10 over Sturgeon River**. 53.7246, -114.0019. Alberta 1636-1.
- [x] **Z582 Range Road 273 over Sturgeon River**. 53.7195, -113.9419. Alberta 70827-2.
- [x] **Z583 Highway 37 over Sturgeon River**. 53.7156, -113.9317. Alberta 7848-1.
- [x] **Z584 Highway 37 over Rivière Qui Barre**. 53.7163, -113.8525. Alberta 2150-2.
- [x] **Z585 Range Road 31A over Sturgeon River**. 53.7137, -114.3306. Alberta 7489-1.
- [x] **Z586 Range Road 271 over Sturgeon River**. 53.7131, -113.8609. Alberta 78734-1.
- [x] **Z587 Highway 44 over Sturgeon River**. 53.7115, -113.8186. Alberta 436-1.
- [x] **Z588 Range Road 185**. 53.7080, -112.6316. No Alberta record.
- [x] **Z589 Footbridge over Highway 15**. 53.6993, -113.2217. Alberta 77544-1.
- [x] **Z590 Township Road 544 over Sturgeon River**. 53.6874, -113.7964. Alberta 334-1.
- [x] **Z591 Range Road 251 over Sturgeon River**. 53.6858, -113.5685. Alberta 7513-2.
- [x] **Z592 Township Road 544 over Ross Creek**. 53.6868, -113.1426. Alberta 151-1.
- [x] **Z593 Local road over Sturgeon River**. 53.6842, -114.5915. Alberta 7622-1.
- [x] **Z594 Range Road 263 over Sturgeon River**. 53.6674, -113.7646. Alberta 1420-1.
- [x] **Z595 Villeneuve Road over Tributary To Sturgeon River**. 53.6580, -113.6936. Alberta 160-1.
- [x] **Z596 Range Road 262 over Sturgeon River**. 53.6389, -113.7382. Alberta 1658-1.
- [x] **Z597 Perron Street over Sturgeon River**. 53.6355, -113.6271. Alberta 506-2.
- [x] **Z598 Range Road 181 over Beaverhill Creek**. 53.6357, -112.5326. Alberta 70049-1.
- [x] **Z599 Sangudo Subdivision over Sturgeon River**. 53.6309, -113.6335. No Alberta record.
- [x] **Z600 Amisk Wâciw Âsokan (Beaver Hills Bridge)**. 53.6285, -113.3224. No Alberta record.
- [x] **Z601 Township Road 540 over Beaverhill Creek**. 53.6289, -112.5280. Alberta 1392-1.
- [x] **Z602 Meadowview Drive over Sturgeon River**. 53.6176, -113.7155. Alberta 2212-1.
- [x] **Z603 Range Road 180 over Beaverhill Creek**. 53.6097, -112.5083. No Alberta record.
- [x] **Z604 Highway 44 over Atim Creek**. 53.5971, -113.8143. Alberta 8745-1.
- [x] **Z605 Service road over road**. 53.6006, -113.4466. No Alberta record.
- [x] **Z606 Township Road 534 over Beaverhill Creek**. 53.5998, -112.5014. No Alberta record.
- [x] **Z607 Winterburn Road NW over Anthony Henday Drive NW**. 53.5827, -113.6893. Alberta 85477-1.
- [x] **Z608 Range Road 40B over Yellowhead Highway**. 53.5700, -114.4653. Alberta 77534-1.
- [x] **Z609 Yellowhead Highway over Range Road 35**. 53.5701, -114.4194. Alberta 77389-2, 77389-1.
- [x] **Z610 Ramp over Yellowhead Highway**. 53.5692, -114.1578. Alberta 77750-1.
- [x] **Z611 Footbridge over 118 Avenue NW**. 53.5703, -113.5065. No Alberta record.
- [x] **Z612 Footbridge over Local Road**. 53.5703, -113.4572. Alberta 82242-1.
- [x] **Z613 82 Street NW over Rat Creek**. 53.5600, -113.4673. Alberta 81893-1.
- [x] **Z614 Footbridge**. 53.5627, -113.2654. No Alberta record.
- [x] **Z615 Footbridge**. 53.5616, -113.2625. No Alberta record.
- [x] **Z616 Jasper Avenue NW**. 53.5504, -113.4740. No Alberta record.
- [x] **Z617 Footbridge over Rowland Road NW**. 53.5499, -113.4585. Alberta 82143-1.
- [x] **Z618 Footbridge over Wayne Gretzky Drive NW**. 53.5466, -113.4420. Alberta 76873-1.
- [x] **Z619 142 Street NW over Mackinnon Ravine**. 53.5387, -113.5656. Alberta 76867-1.
- [x] **Z620 Footbridge**. 53.5385, -113.4951. No Alberta record.
- [x] **Z621 Footbridge over 98 Avenue NW**. 53.5379, -113.4768. Alberta 82187-1.
- [x] **Z622 Service road over railway**. 53.5364, -113.3710. No Alberta record.
- [x] **Z623 142 Street NW over MacKenzie Ravine**. 53.5291, -113.5656. Alberta 76868-1.
- [x] **Z624 Railway bridge over 109 Street NW**. 53.5341, -113.5092. No Alberta record.
- [x] **Z625 Footbridge**. 53.5276, -113.4862. No Alberta record.
- [x] **Z626 Service road**. 53.5291, -113.0023. No Alberta record.
- [x] **Z627 Service road over 170 Street NW**. 53.5216, -113.6156. Alberta 82162-1.
- [x] **Z628 Saskatchewan Drive NW over Fort Hill Road NW**. 53.5232, -113.5047. Alberta 81975-2.
- [x] **Z629 Footbridge over Belgravia Road NW**. 53.5067, -113.5322. Alberta 82156-1.
- [x] **Z630 Hillshire Boulevard**. 53.5093, -113.2767. No Alberta record.
- [x] **Z631 69 Avenue NW**. 53.5025, -113.6651. No Alberta record.
- [x] **Z632 Footbridge over Wolf Willow Ravine**. 53.5029, -113.6024. No Alberta record.
- [x] **Z633 Footbridge over Patricia Ravine**. 53.5037, -113.5933. No Alberta record.
- [x] **Z634 Whitemud Drive NW over Local Road**. 53.5036, -113.5668. Alberta 76764-2.
- [x] **Z635 Footbridge over Whitemud Creek**. 53.5047, -113.5619. Alberta 85138-1.
- [x] **Z636 Ramp**. 53.5049, -113.5360. No Alberta record.
- [x] **Z637 Footbridge over creek**. 53.4895, -113.6008. No Alberta record.
- [x] **Z638 Footbridge over Whitemud Drive NW**. 53.4826, -113.5660. No Alberta record.
- [x] **Z639 Cameron Heights Drive NW**. 53.4718, -113.6343. No Alberta record.
- [x] **Z640 Footbridge over Terwillegar Drive NW**. 53.4616, -113.5872. Alberta 85164-1.
- [x] **Z641 23 Avenue NW over Whitemud Creek**. 53.4554, -113.5484. Alberta 191-2.
- [x] **Z642 Footbridge over Whitemud Creek**. 53.4617, -113.5483. Alberta 82243-1.
- [x] **Z643 Local road over creek**. 53.4467, -113.6058. No Alberta record.
- [x] **Z644 Footbridge over Blackmud Creek**. 53.4461, -113.5150. No Alberta record.
- [x] **Z645 23 Avenue NW**. 53.4540, -113.3539. No Alberta record.
- [x] **Z646 Camrose Subdivision**. 53.4510, -113.3386. No Alberta record.
- [x] **Z647 66 Street NW over Anthony Henday Drive NW**. 53.4356, -113.4415. Alberta 85067-1.
- [x] **Z648 Footbridge**. 53.4298, -113.6179. No Alberta record.
- [x] **Z649 Rabbit Hill Road NW over Anthony Henday Drive NW**. 53.4306, -113.5828. No Alberta record.
- [x] **Z650 Ellerslie Road SW over Whitemud Creek**. 53.4249, -113.5669. Alberta 1588-1.
- [x] **Z651 Ellerslie Road SW**. 53.4248, -113.4989. No Alberta record.
- [x] **Z652 30 Avenue SW over Blackmud Creek**. 53.4067, -113.5180. Alberta 8609-2.
- [x] **Z653 41 Avenue SW**. 53.3958, -113.6073. No Alberta record.
- [x] **Z654 Range Road 245B over Blackmud Creek**. 53.3872, -113.5174. Alberta 76920-1.
- [x] **Z655 Genesee Bridge over North Saskatchewan River**. 53.3777, -114.2796. Alberta 74232-1.
- [x] **Z656 73 Avenue SW over Whitemud Creek**. 53.3669, -113.6024. Alberta 1355-1.
- [x] **Z657 Township Road 510 over Blackmud Creek**. 53.3668, -113.5167. Alberta 483-1.
- [x] **Z658 Nisku Spine Road over Blackmud Creek**. 53.3564, -113.5127. Alberta 300-2.
- [x] **Z659 167 Street SW over Whitemud Creek**. 53.3546, -113.6105. Alberta 1267-1.
- [x] **Z660 Highway 626 over Amisk Creek**. 53.3524, -112.5562. Alberta 1271-1.
- [x] **Z661 Highway 770 over Local Road**. 53.3364, -114.3035. Alberta 79766-1.
- [x] **Z662 105 Avenue SW over Whitemud Creek**. 53.3380, -113.6199. Alberta 786-1.
- [x] **Z663 Highway 625 over Blackmud Creek**. 53.3379, -113.4929. Alberta 8949-1.
- [x] **Z664 Poundmaker Trail over Amisk Creek**. 53.3211, -112.5427. Alberta 71683-1.
- [x] **Z665 Township Road 502A over Strawberry Creek**. 53.3113, -114.0525. Alberta 746-1.
- [x] **Z666 Township Road 502 over Whitemud Creek**. 53.3088, -113.6373. Alberta 7072-1.
- [x] **Z667 Range Road 281 over Weed Creek**. 53.2999, -113.9804. Alberta 7066-1.
- [x] **Z668 Range Road 265 over Tributary To Conjuring Creek**. 53.3005, -113.7811. Alberta 6546-1.
- [x] **Z669 Range Road 271 over Conjuring Creek**. 53.2887, -113.8296. Alberta 7070-1.
- [x] **Z670 Range Road 185 over Amisk Creek**. 53.2866, -112.6114. Alberta 7649-1.
- [x] **Z671 Range Road 15 over Strawberry Creek**. 53.2816, -114.1233. Alberta 6547-1.
- [x] **Z672 Township Road 500 over Tributary To Weed Creek**. 53.2796, -113.9668. Alberta 74642-1.
- [x] **Z673 Township Road 500 over Conjuring Creek**. 53.2796, -113.8219. Alberta 138-1.
- [x] **Z674 Township Road 500 over Tributary To Conjuring Creek**. 53.2796, -113.7443. Alberta 7065-1.
- [x] **Z675 50 Street over Queen Elizabeth II Highway**. 53.2841, -113.5497. Alberta 77994-1.
- [x] **Z676 Range Road 20A over Strawberry Creek**. 53.2730, -114.1706. Alberta 1248-1.
- [x] **Z677 Highway 622 over Strawberry Creek**. 53.2732, -114.1588. Alberta 77212-1.
- [x] **Z678 Highway 39 over Whitemud Creek**. 53.2651, -113.6392. Alberta 622-1.
- [x] **Z679 Range Road 184 over Amisk Creek**. 53.2732, -112.5870. Alberta 1519-2.
- [x] **Z680 Range Road 23 over Strawberry Creek**. 53.2645, -114.2195. Alberta 72607-1.
- [x] **Z681 Range Road 280 over Tributary To Weed Creek**. 53.2591, -113.9517. Alberta 8149-1.
- [x] **Z682 Township Road 494 over Tributary To Weed Creek**. 53.2506, -113.9485. Alberta 9653-1.
- [x] **Z683 Ramp over Queen Elizabeth II Highway**. 53.2527, -113.5617. Alberta 75522-1.
- [x] **Z684 Range Road 11 over Weed Creek**. 53.2409, -114.0246. Alberta 1720-1.
- [x] **Z685 Round Hill Subdivision**. 53.2409, -112.5258. No Alberta record.
- [x] **Z686 Range Road 32 over Strawberry Creek**. 53.2251, -114.3429. Alberta 9204-1.
- [x] **Z687 Range Road 31 over Strawberry Creek**. 53.2263, -114.3186. Alberta 72209-1.
- [x] **Z688 52 Street over Weed Creek**. 53.2341, -114.0506. Alberta 7750-1.
- [x] **Z689 Range Road 33A over Little Strawberry Creek**. 53.2204, -114.3673. Alberta 8883-1.
- [x] **Z690 Breton Subdivision over Weed Creek**. 53.2247, -114.0697. No Alberta record.
- [x] **Z691 Township Road 492 over Weed Creek**. 53.2215, -114.0682. Alberta 2099-1.
- [x] **Z692 Township Road 490 over Weed Creek**. 53.1924, -114.0680. Alberta 1266-1.
- [x] **Z693 Township Road 484 over Little Strawberry Creek**. 53.1633, -114.4112. Alberta 8880-1.
- [x] **Z694 Township Road 482 over Highway 2**. 53.1342, -113.5981. Alberta 75678-1.
- [x] **Z695 Range Road 10 over Weed Creek**. 53.1249, -114.0019. Alberta 72362-1.
- [x] **Z696 Highway 616 over Queen Elizabeth II Highway**. 53.0905, -113.5982. Alberta 75667-1.
- [x] **Z697 45 Avenue over Eyot Creek**. 53.0906, -113.4774. Alberta 910-1.
- [x] **Z698 Highway 2A over Pipestone Creek**. 53.0792, -113.4659. Alberta 72548-1.
- [x] **Z699 Range Road 243A over Pipestone Creek**. 53.0694, -113.4493. Alberta 359-1.
- [x] **Z700 Local road over Tributary To Pigeon Lake**. 53.0547, -114.1777. Alberta 1732-1.
- [x] **Z701 Range Road 263 over Pipestone Creek**. 53.0539, -113.7322. Alberta 8483-1.
- [x] **Z702 Range Road 242 over Pipestone Creek**. 53.0491, -113.4151. Alberta 727-1.
- [x] **Z703 Township Road 472 over Pipestone Creek**. 53.0471, -113.4095. Alberta 6718-1.
- [x] **Z704 Highway 2A over Bigstone Creek**. 53.0384, -113.4361. Alberta 72545-1.
- [x] **Z705 Range Road 234 over Pipestone Creek**. 53.0370, -113.3232. Alberta 368-1.
- [x] **Z706 Range Road 232 over Pipestone Creek**. 53.0274, -113.2699. Alberta 264-1.
- [x] **Z707 Township Road 470 over Queen Elizabeth II Highway**. 53.0179, -113.6282. Alberta 75722-1.
- [x] **Z708 Township Road 470 over Bigstone Creek**. 53.0180, -113.4439. Alberta 168-1.
- [x] **Z709 Range Road 252 over Bigstone Creek**. 53.0018, -113.5354. Alberta 1948-1.
- [x] **Z710 Range Road 251 over Bigstone Creek**. 52.9991, -113.5114. Alberta 335-1.
- [x] **Z711 Range Road 250 over Bigstone Creek**. 52.9964, -113.4870. Alberta 507-1.
- [x] **Z712 Range Road 245 over Bigstone Creek**. 53.0015, -113.4628. Alberta 688-1.
- [x] **Z713 Range Road 231A over Pipestone Creek**. 53.0019, -113.2308. Alberta 261-1.
- [x] **Z714 Township Road 464 over Maskwa Creek**. 52.9889, -113.5399. Alberta 245-1.
- [x] **Z715 Range Road 231 over Weiller Creek**. 52.9856, -113.2203. Alberta 456-1.
- [x] **Z716 Highway 13 over Pipestone Creek**. 52.9941, -113.2140. Alberta 76301-1.
- [x] **Z717 Highway 822 over Pipestone Creek**. 52.9799, -113.1987. Alberta 8029-1.
- [x] **Z718 Range Road 220 over Battle River**. 52.9689, -113.0733. Alberta 8521-1.
- [x] **Z719 Highway 13 over Queen Elizabeth II Highway**. 52.9598, -113.6469. Alberta 75555-1.
- [x] **Z720 Highway 613 over Weiller Creek**. 52.9597, -113.2782. Alberta 543-1.
- [x] **Z721 Township Road 462 over Battle River**. 52.9593, -113.1733. Alberta 1340-1.
- [x] **Z722 Range Road 215A over Battle River**. 52.9574, -113.0338. Alberta 985-1.
- [x] **Z723 Range Road 215A**. 52.9604, -113.0328. No Alberta record.
- [x] **Z724 Highway 21 over Battle River**. 52.9488, -112.9641. Alberta 875-1.
- [x] **Z725 Township Road 455 over Highway 2**. 52.9162, -113.6440. Alberta 75723-1.
- [x] **Z726 Township Road 454 over Battle River**. 52.9016, -113.2031. Alberta 1440-1.
- [x] **Z727 Secondary Highway 611 over Queen Elizabeth II Highway**. 52.8434, -113.6439. Alberta 75724-1.
- [x] **Z728 Menaik Road over Queen Elizabeth II Highway**. 52.7854, -113.6439. Alberta 75725-1.
- [x] **Z729 Township Road 435 over Queen Elizabeth II Highway**. 52.7417, -113.6438. Alberta 75726-1.
- [x] **Z730 Queen Elizabeth II Highway over Highway 53**. 52.6762, -113.6514. Alberta 75651-1, 75651-2.
- [x] **Z731 Queen Elizabeth II Highway over Battle River**. 52.6580, -113.6611. Alberta 75535-2, 75535-1.
- [x] **Z732 Matejka Road over Queen Elizabeth II Highway**. 52.6385, -113.6637. Alberta 75754-1.
- [x] **Z733 Queen Elizabeth II Highway over Wolf Creek**. 52.6223, -113.6635. Alberta 75623-3, 75623-4.
- [x] **Z734 Queen Elizabeth II Highway Northbound over Highway 604**. 52.5796, -113.6630. Alberta 75661-1, 75661-2.
- [x] **Z735 Ramp over Queen Elizabeth II Highway**. 52.5591, -113.6628. Alberta 75644-1.
- [x] **Z736 C and E Trail over Queen Elizabeth II Highway**. 52.5110, -113.6862. Alberta 75341-1.
- [x] **Z737 Queen Elizabeth II Highway over Highway 12**. 52.4632, -113.7849. Alberta 75340-1, 75340-2.
- [x] **Z738 Queen Elizabeth II Highway over Hoadley Subdivision**. 52.4434, -113.8049. Alberta 75339-1, 75339-2.
- [x] **Z739 Highway 597 over Queen Elizabeth II Highway**. 52.3749, -113.8216. Alberta 76565-2.
- [x] **Z740 Queen Elizabeth II Highway over Blindman River**. 52.3581, -113.8350. Alberta 75338-2.
- [x] **Z741 Queen Elizabeth II Highway over Brazeau Subdivision**. 52.3377, -113.8513. Alberta 75337-2, 75337-1.
- [x] **Z742 Township Road 390 over Queen Elizabeth II Highway**. 52.3175, -113.8611. Alberta 75336-1.
- [x] **Z743 Highway 11 over Queen Elizabeth II Highway**. 52.2873, -113.8611. Alberta 75420-5, 75420-1.
- [x] **Z744 Edgar Industrial Drive over Red Deer Subdivision**. 52.2886, -113.8555. Alberta 80646-1, 81557-1.
- [x] **Z745 Red Deer Subdivision over Red Deer River**. 52.2679, -113.8639. No Alberta record.
- [x] **Z746 Queen Elizabeth II Highway over Red Deer River**. 52.2685, -113.8631. Alberta 75335-1.
- [x] **Z747 Township Road 382**. 52.2592, -113.8578. No Alberta record.
- [x] **Z748 Footbridge over Red Deer River**. 52.2636, -113.8502. No Alberta record.
- [x] **Z749 32 Street over Queen Elizabeth II Highway**. 52.2489, -113.8414. Alberta 75334-1.
- [x] **Z750 Footbridge**. 52.2513, -113.8411. No Alberta record.
- [x] **Z751 Queen Elizabeth II Highway over Taylor Drive**. 52.2324, -113.8229. Alberta 75332-4, 75332-5.
- [x] **Z752 Ramp over Queen Elizabeth II Highway**. 52.2277, -113.8158. Alberta 75331-5.
- [x] **Z753 McKenzie Road over Queen Elizabeth II Highway**. 52.2012, -113.8142. Alberta 79481-1.
- [x] **Z754 Highway 42 over Queen Elizabeth II Highway**. 52.1430, -113.8139. Alberta 77349-1.
- [x] **Z755 Township Road 354 over Queen Elizabeth II Highway**. 52.0263, -113.9307. Alberta 75945-1.
- [x] **Z756 Highway 54 over Queen Elizabeth II Highway**. 52.0024, -113.9621. Alberta 79076-1.
- [x] **Z758 Highway 27 over Queen Elizabeth II Highway**. 51.7944, -114.0254. Alberta 76158-1.
- [x] **Z759 Highway 582 over Queen Elizabeth II Highway**. 51.6639, -114.0255. Alberta 77129-1.
- [x] **Z760 Highway 581 over Highway 2**. 51.5620, -114.0251. Alberta 77426-1.
- [x] **Z761 Township Road 292 over Queen Elizabeth II Highway**. 51.4747, -114.0251. Alberta 77910-1.
- [x] **Z762 Township Road 285 over Queen Elizabeth II Highway**. 51.4312, -114.0019. Alberta 78123-1.
- [x] **Z763 Township Road 282 over Queen Elizabeth II Highway**. 51.3873, -114.0019. Alberta 77919-1.
- [x] **Z764 Veterans Boulevard NE over Queen Elizabeth II Highway**. 51.3000, -114.0018. Alberta 76848-2.
- [x] **Z765 Footbridge over Queen Elizabeth II Highway**. 51.2830, -114.0015. Alberta 78222-1.
- [x] **Z766 Ramp over Yankee Valley Boulevard SE**. 51.2708, -114.0015. Alberta 76849-10, 76849-2.
- [x] **Z767 40 Avenue SW over Main Street S**. 51.2564, -114.0051. Alberta 84209-1.
- [x] **Z768 40 Avenue SW over Queen Elizabeth II Highway**. 51.2565, -114.0015. Alberta 84102-1.
- [x] **Z769 Township Road 263 over Nose Creek**. 51.2272, -113.9968. Alberta 72109-1.
- [x] **Z770 Township Road 262 over Queen Elizabeth II Highway**. 51.2126, -114.0015. Alberta 76850-1.
- [x] **Z771 Township Road 262 over Nose Creek**. 51.2125, -113.9967. Alberta 1015-3.
- [x] **Z772 Ramp over Queen Elizabeth II Highway**. 51.1977, -114.0015. Alberta 84105-1.
- [x] **Z773 Railway bridge over Nose Creek**. 51.1868, -114.0061. No Alberta record.
- [x] **Z774 Yellowhead Highway over the Pembina River, Entwistle**. 53.5921, -115.0032. Alberta 75014-1.
- [x] **Z775 Highway 16A over the Pembina River, Entwistle**. 53.5997, -115.0039. Alberta 07740-2.
- [x] **Z776 40 Avenue SW over Red Deer Subdivision**. 51.2563, -114.0083. Alberta 84184-1, 84184-2.
- [x] **Z777 Highway 644 over Redwater River**. 53.9490, -113.0621. Alberta 8495-1.
- [x] **Z778 Highway 627 over the mine haul road**. 53.4541, -114.4875. Alberta 79324-1.
- [x] **Z779 Range Road 270 over Falun Creek**. 53.0000, -113.7757. Alberta 7434-1.

### North Saskatchewan crossings from the full Alberta list, Where 1

Added 2026-12-21 from the headwaters-to-border list in `bridges.md` (codes R284 to R296 and R323 to R332). Upstream to downstream. None lies on a line between the six fields or just beyond one, so Where is 1. Look is scored from the name, the year and the crossing type only; no silhouette, aerial or street view was checked, so treat each Look as provisional. R284, R286 and part of R288 are modelled.

- [x] **R284 Old Icefields Parkway bridge** (OSM way 779008261). 52.1725, -117.0638. Look 1, Where 1. Track bridge over the upper river. **Can be built (reviewed 2026-12-27):** a concrete bridge dated 1938 with a curved underside and solid panelled parapets, where the river drops into a rock cleft. Photographs show the side and parapet; the aerial gives the line and about 19 m length. No 1 m LiDAR, so set it on the sim's own terrain (`altitudeIsAgl`) instead of a surveyed level. Photographs: https://robertspohl.blogspot.com/2021/10/old-right-of-way.html, https://autumnsky.zenfolio.com/rockies/icefields/big-bend-peak **Modelled 2026-12-27** by `tools/site_r284.py` and `tools/oldparkway.py`. Not compiled, not seen in the sim.
- [ ] **R285 Old Icefields Parkway bridge** (OSM way 779008260). 52.1720, -117.0580. Look 1, Where 1. Track bridge over the upper river, beside R284. **Can be built (reviewed 2026-12-27):** the matching concrete bridge dated 1939, about 20 m, where the river leaves the cleft, about 400 m east of R284. Same parapets; one end is broken. The underside was not seen; assume R284's. No 1 m LiDAR, so set it on the sim's own terrain (`altitudeIsAgl`) instead of a surveyed level. Photographs: https://robertspohl.blogspot.com/2020/09/highway-right-of-way.html **Dropped 2026-12-29:** the track is long gone, so William had the model removed.
- [x] **R286 Track bridge** (OSM way 663996306). 52.1209, -116.9839. Look 1, Where 1. Not a footbridge by its tags. **Can be built as a plain deck (reviewed 2026-12-27):** the aerial shows a narrow bridge, about 11 m by 3 m, over the river. No ground photograph or description found, so type and railings would be guesses. No 1 m LiDAR, so set it on the sim's own terrain (`altitudeIsAgl`) instead of a surveyed level. **Modelled 2026-12-27** by `tools/site_r286.py`, a plain timber deck on steel beams (a guess). Not compiled, not seen in the sim.
- [ ] **R287 Saskatchewan River Crossing**, Highway 93 at Highway 11. 51.970, -116.721. Look 1, Where 1. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [x] **R288 Bighorn Dam**, Range Road 171A / Jackpine Road, two crossings of two arms of Abraham Lake, one seasonal. 52.327, -116.332 and 52.309, -116.330. Look 2, Where 1. A dam crest road is larger than a girder, hence Look 2. **Can be built in part (reviewed 2026-12-27):** the aerial shows the crossing in OSM (way 286019018) is the access bridge to the dam's water intake, about 67 m by 5 m, with a square intake tower about 10 m wide at the end. Heights, piers and the tower's look need a photograph. The dam is an earth bank, so the sim's terrain should already have it. No 1 m LiDAR. **Intake walkway and tower modelled 2026-12-27** by `tools/site_r288.py`; every height is a guess. The dam is not modelled. Not compiled, not seen in the sim.
- [ ] **R289 Highway 734 bridge**, south of Nordegg (1926). 52.396, -116.075. Look 1, Where 1. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [ ] **R290 CN railway bridge**, southwest of Rocky Mountain House. 52.344, -115.034. Look 1, Where 1. **Not built (2026-12-27):** the LiDAR gives the deck level (988.2 m) and line, but no source gives the spans or the form, and no street photo was found.
- [x] **R291 Highway 11 bridge**, Rocky Mountain House (1971). 52.410, -114.954. Look 1, Where 1. Modelled 2026-12-26 by `tools/site_r291.py`; not seen in the sim.
- [ ] **R292 CN railway bridge**, Rocky Mountain House. 52.375, -114.941. Look 1, Where 1. **Not built (2026-12-27):** the LiDAR gives the deck level (about 977 m) and line, but no source gives the spans or the form, and no street photo was found.
- [x] **R293 Highway 11A bridge**, Rocky Mountain House (2005). 52.376, -114.937. Look 1, Where 1. Modelled 2026-12-26 by `tools/site_r293.py`; not seen in the sim.
- [ ] **R294 Highway 22 bridge**, east of Drayton Valley (2014). 53.206, -114.929. Look 1, Where 1. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [ ] **R295 Highway 759 bridge**, south of Tomahawk (1981). 53.315, -114.758. Look 1, Where 1. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [ ] **R296 Genesee Bridge**, Highway 770, northeast of Genesee (1966). 53.377, -114.279. Look 1, Where 1. About 45 km west of CYEG, not on a line between the fields. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [x] **R324 Highway 831 bridge**, south of Waskatenau (1963). 54.060, -112.780. Look 1, Where 1. Modelled 2026-12-26 by `tools/site_r324.py`; not seen in the sim.
- [ ] **R325 Highway 855 bridge**, south of Smoky Lake (1972). 53.990, -112.476. Look 1, Where 1. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [ ] **R326 Highway 857 bridge**, north of Willingdon (1962). 53.975, -112.150. Look 1, Where 1. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [ ] **R327 Highway 36 bridge**, Brosseau to Duvernay. 53.790, -111.689. Look 1, Where 1. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [ ] **R328 Highway 881 bridge**, south of St. Paul (1970). 53.755, -111.222. Look 1, Where 1. **Not built (2026-12-27):** no 1 m LiDAR. The 30 m model is 1 to 5 m too low at the bridge ends (tested on eight bridges).
- [x] **R329 Highway 41 bridge**, south of Elk Point (1983). 53.862, -110.897. Look 1, Where 1. Modelled 2026-12-26 by `tools/site_r329.py`; not seen in the sim.
- [x] **R330 Highway 893 bridge**, south of Heinsburg (1961). 53.771, -110.533. Look 1, Where 1. Modelled 2026-12-26 by `tools/site_r330.py`; not seen in the sim.
- [x] **R331 Highway 897 bridge**, north of Marwayne (1957). 53.660, -110.336. Look 1, Where 1. Modelled 2026-12-26 by `tools/site_r331.py`; not seen in the sim.
- [x] **R332 Highway 17 bridge**, south of Onion Lake, on the Saskatchewan border (1985). 53.603, -110.012. Look 1, Where 1. Modelled 2026-12-26 by `tools/site_r332.py`; not seen in the sim.

## 7. Stations

Not bridge models. A canopy is a later pass. Elevated stations are already inside a bridge box above; the line here is so they are not also built as a freestanding station.

The order is how close the platform sits to a CYXD final. Kingsway and NAIT are on the airport side of the downtown picture. They still wait, because a platform does not rank with a truss.

### On a guideway already in this list

- [x] **P157 Davies** — with T127 (built with it, 2026-11-23). Do not open a second task.
- [x] **P163 West Edmonton Mall** and **P164 Misericordia** — with T131.

### Open, at grade, near CYXD

NAIT / Blatchford Market (P147) and Blatchford Gate (P148) are inside the CYXD airport polygon. They are in the do-not-model section.

- [x] **P146 Kingsway / Royal Alex**. 53.55803, -113.50147. About 0.2 km off the runway 30 centerline, 1.4 km south of the threshold. South of the airport polygon.
- [x] **P139 Coliseum**. 53.57068, -113.45838. On T130.
- [x] **P140 Stadium**. 53.55995, -113.47071.

### Open, at grade, on the runway 30 side of downtown

These are the street stops a runway 30 arrival flies past. P152 is the platform at the bottom of the R310 ramp, and B254 sits with that stop. Build both with the bridge. The briefs are in `reference/P152-muttart/` and `reference/P152-muttart/B254-conservatory/`.

- [x] **P149 102 Street**. 53.54317, -113.49524.
- [x] **P150 Churchill**. 53.54377, -113.48904. Valley Line stop is at street level. Capital and Metro platforms are underground. One surface stop.
- [x] **P151 Quarters**. 53.54440, -113.48405.
- [x] **P152 Muttart**. 53.53621, -113.48000. At grade, at the bottom of the south ramp off R310. Side platforms and a low canopy, plus B254 beside the stop. Build both with the R310 box. Briefs: `reference/P152-muttart/` and `reference/P152-muttart/B254-conservatory/`.

### Open, at grade, the rest

- [x] **P137 Clareview**. 53.60177, -113.41142. The yard west of the Kathleen Andrews Transit Garage is the only thing here that reads from the air, and it is track, not a station building.
- [x] **P138 Belvedere**. 53.58805, -113.43348.
- [x] **P141 Health Sciences / Jubilee**. 53.52006, -113.52589.
- [x] **P142 McKernan / Belgravia**. 53.51308, -113.52619.
- [x] **P143 South Campus / Fort Edmonton Park**. 53.50287, -113.52842.
- [x] **P144 Southgate**. 53.48576, -113.51678. Just north of T129.
- [x] **P145 Century Park**. 53.45731, -113.51637.
- [x] **P153 Strathearn**. 53.53171, -113.46231.
- [x] **P154 Holyrood**. 53.52751, -113.45740.
- [x] **P155 Bonnie Doon**. 53.51981, -113.45538.
- [x] **P156 Avonmore**. 53.51046, -113.45508. North of T127.
- [x] **P158 Millbourne / Woodvale**. 53.47469, -113.43896. South of T128.
- [x] **P159 Grey Nuns**. 53.46243, -113.43451.
- [x] **P160 Mill Woods**. 53.45839, -113.43097.

Underground, and not a scenery object: Central, Bay/Enterprise Square, Corona, Government Centre, University, and MacEwan. Churchill's Capital and Metro platforms are in that set.

### Under construction, at grade

Valley Line West and Capital Line South phase 1. No platform until the guideways in tier 2 exist. Centres are estimated on the mapped centreline. The Valley Line West stops are placeholders (plain platforms and canopies), built 2026-12-27.

- [x] **P161 Lewis Farms**. 53.5228, -113.6670 West of T132.
- [x] **P162 Aldergrove / Belmead**. 53.5212, -113.6483
- [x] **P165 Meadowlark**. 53.5218, -113.5949
- [x] **P166 Glenwood / Sherwood**. 53.5316, -113.5903
- [x] **P167 Jasper Place**. 53.5398, -113.5903
- [x] **P168 Stony Plain Road / 149 Street**. 53.5413, -113.5805
- [x] **P169 Grovenor / 142 Street**. 53.5432, -113.5646
- [x] **P170 Glenora**. 53.5465, -113.5503
- [x] **P171 124 Street**. 53.5470, -113.5368
- [x] **P172 Brewery / 120 Street**. 53.5462, -113.5277
- [x] **P173 The Yards / 116 Street**. 53.5462, -113.5204
- [x] **P174 MacEwan Arts / 112 Street**. 53.5462, -113.5139
- [x] **P175 NorQuest**. 53.5453, -113.5049
- [x] **P176 Alex Decoteau**. 53.5430, -113.5020
- [x] **P177 Twin Brooks**. 53.44031, -113.51857.
- [x] **P178 Heritage Valley North**. 53.42598, -113.54558. End of Capital Line South phase 1.
- [x] **B409 D.L. MacDonald Yard**. 53.5960, -113.4206. Between Belvedere and Clareview.
- [x] **B410 Gerry Wright Operations and Maintenance Facility**. 53.4869, -113.4394. Valley Line, north of Whitemud Drive.
- [x] **B411 Lewis Farms Storage Facility**. 53.5215, -113.6645. Valley Line West, south of the Lewis Farms stop.
- [x] **B412 Llew Lawrence Operations and Maintenance Facility**. 53.4304, -113.5407. Capital Line South, south of the Henday.

## 8. Buildings, lowest tier

Added 2026-10-15. These are buildings, not bridges, so they carry no Look or Where score. They were to wait until sections 1 to 7 were done; William started them on 2026-12-27. The inventory has no coordinates for them. Survey each centre against an aerial and a photo before placing it. Nothing goes inside the `CYXD Airport Area` polygon. Codes B261 to B275 are the buildings in this box. The B prefix is the building prefix (B254 and B255 are already buildings), and no number in the range is used elsewhere. Chinatown Gates is one code. Codes B276 to B280 are the churches.

- [x] **Strathearn churches**, every church in Strathearn. Overpass query for amenity=place_of_worship on 2026-10-15 found three churches inside the Strathearn boundary (OSM relation 7820858): B276, B277 and B278.
- [x] **Churches bordering the streets of Strathearn**. The boundary runs along 85 Street NW, Connors Road NW and 95 Avenue NW (longest runs in the outline). Two churches are outside the boundary and front one of those streets: B279 and B280. A church that is inside and also fronts a boundary street is counted once, in the first group. The Sisters of Our Lady of Charity (OSM relation 15307341) is 164 m north of the boundary, has no address tagged, and is not on a boundary street, so it is left out.
- [ ] **B261 Strathearn Heights apartments**. Northwest corner of 95 Avenue and 87 Street NW, the site of the Strathearn Heights Apartment Complex (addresses 9518 and 9560 87 Street NW, 8720 to 8724 95 Avenue NW). Centre 53.534110, -113.462324 (OSM way 561279064, Strathearn Heights landuse polygon, centroid). The centroid is 254 m north of 95 Avenue and 116 m from 87 Street, so it is not at the corner. Centre to survey.
- [x] **B262 Holyrood Gardens Tower** ("The Beacon Apartments at East Junction"), 9009 85 Street NW, on the 85 Street / Connors Road circle, beside the Holyrood LRT stop (P154). Modelled 2026-11-23 by `tools/site_b262.py`: OSM ways 1221215089 (tower square, 26 levels, 86 m) and 1209666933 (outline with the six-storey back wing); the form is from the developer's 2018 rendering. City permit 298214168: 26 floors. Centre 53.52574, -113.45657 (the OSM outline; the permit geocode is an address point 87 m north). Built (exit 0), not seen in the sim. Brief: `reference/B262-holyrood-gardens/`.
- [x] **B263 Ambulance station complex**. On the south side of Connors Road, between 83 Street and 85 Street. OSM way 322964792, "EMS Bonnie Doon Station #28" (Alberta Health Services, emergency=ambulance_station), addr 8939 83 Street NW. Centre 53.524345, -113.457542, which is 82 m south of Connors Road. This is not the Northwest EMS Station at 13443 149 Street. Confirm the address before surveying. **Modelled 2026-12-27** by `tools/site_b263.py`. Not compiled, not seen in the sim.
- [x] **B264 TELUS building**. On 83 Street, between the ambulance station and the Bonnie Doon Mall library, south of Connors Road. No address found in public sources, and OSM search by name, operator and telecom tags in the Bonnie Doon area found no TELUS feature. No centre added. Confirm the address before surveying. **Modelled 2026-12-27** by `tools/site_b264.py` as 8807 85 Street NW (OSM way 322965214, centre 53.52396, -113.45784), with the 79 m lattice mast east of it. Confirmed by the TELUS board on its west wall (Street View, July 2025), which is modelled. Not compiled, not seen in the sim.
- [x] **B265 Bonnie Doon Mall library**, at the north end of the mall. OSM way 323065257 is "Edmonton Public Library - Idylwylde Branch", 8310 88 Avenue NW (amenity=library). Centre 53.523807, -113.456751, about 320 m north of the mall's OSM centre (way 23239693, Bonnie Doon Shopping Centre, 8330 82 Street NW). Confirmed as the Idylwylde Branch. Centre to survey. **Modelled 2026-12-27** by `tools/site_b265.py`, with the health centre joined to it. Walls from Street View. Not compiled, not seen in the sim.
- [x] **B266 House at 9538 85 Street**. Address as given. OSM way 322974088 (building=house, addr 9538 85 Street NW). Centre 53.533113, -113.458055. **Modelled 2026-12-27** as one of the 85 Street houses (`tools/houses85.py`): brick, with a half-timbered gable. **Since 2026-12-28 B266 is the code of every house on 84 and 85 Street** (William): 85 Street, both sides, 92 to 98 Avenue (`site_b266*.py`, before B413 to B415), and 84 Street, east side, 98 to 106 Avenue (`tools/houses84.py`). Not compiled, not seen in the sim.
- [ ] **B267 House at 25, 51069 Range Road 215**. Address as given. No OSM feature found for this address. Range Road 215 runs north of Edmonton through Redwater and Thorhild, so no centre added. Centre to survey.
- [x] **B268 McNally High School**, 8440 105 Avenue NW, Edmonton AB T6A 1B6. Centre 53.548588, -113.458752 (OSM way 163844299, amenity=school). Replaces the Wikipedia centre, which was about 25 m away. **Modelled 2026-12-27** by `tools/site_b268.py`. Not compiled, not seen in the sim.
- [x] **B269 Edmonton Catholic Diocese** building at the traffic circle at 101 and 85 (as given). The Archdiocese of Edmonton lists its Catholic Pastoral Centre at 8421 101 Avenue, Edmonton AB T6A 0L1. OSM has the Catholic Archdiocese of Edmonton as relation 4510032 (office=religion, addr 8421 101 Avenue NW), a parcel. Centre 53.540737, -113.457878 (parcel centroid). OSM has no traffic circle tagged at 101 and 85. Confirmed as the Catholic Archdiocese of Edmonton building (the Catholic Pastoral Centre at 8421 101 Avenue). Centre to survey. **Modelled 2026-12-27** by `tools/site_b269.py`. Plan traced from the LiDAR; north front from Street View. Not compiled, not seen in the sim.
- [ ] **B270 Kinsman Leisure Centre** (Kinsmen Sports Centre), 9100 Walterdale Hill NW, in Kinsmen Park (TravelAlberta listing). OSM way 31246611 (leisure=sports_centre, Kinsmen Sports Centre, 9100 Walterdale Hill NW). Centre 53.526142, -113.506537. Centre to survey.
- [x] **B271 Rossdale Power Plant**, 10155 96 Avenue NW, Edmonton. OSM way 322964876 (Decommissioned Rossdale Power Plant, building=industrial). Centre 53.529235, -113.498714. Replaces the Wikipedia centre, which was about 10 m away. **Modelled 2026-12-27** by `tools/site_b271.py`: the Low Pressure Plant with its seven stacks. Not compiled, not seen in the sim.
- [ ] **B272 Edmonton Convention Centre**, 9797 Jasper Avenue, Edmonton AB T5J 1N9. OSM way 1288944252 (amenity=conference_centre). Centre 53.541150, -113.485814. Replaces the Wikipedia centre, which was about 40 m away. **On hold (William, 2026-12-27):** the sim may already have it. Check there first.
- [ ] **B273 Canada Place** (the pink building), 9700 Jasper Avenue NW. OSM way 324786133 ("Canada Place Service Canada Centre", office=government, 9700 Jasper Avenue NW). Centre 53.542815, -113.486600. Replaces the Wikipedia centre, which was about 40 m away. **On hold (William, 2026-12-27):** the sim may already have it. Check there first.
- [ ] **B274 Chinatown Gates**. On 97 Street between Jasper Avenue and 101A Avenue (City of Edmonton). No OSM feature found for the gates (searched gate and Chinatown names over the 97 Street block). Gate centre to survey; none added. **On hold (William, 2026-12-27):** the sim may already have them. Check there first.
- [x] **B276 The Church of Jesus Christ of Latter-day Saints**, 9010 85 Street NW. Inside Strathearn. Centre 53.525858, -113.458448 (OSM way 322965284). Modelled 2026-11-24 by `tools/site_b276.py`: the OSM outline, mass heights from the 2018 LiDAR, form from the owner's photos; night lighting, car parks and 27 stock trees. Built (exit 0), not seen in the sim. Brief: `reference/B276-lds-church-85-street/`.
- [x] **B378 Cement Plant** (Lehigh Hanson, formerly Inland Cement), the VFR checkpoint VCCMT on the Edmonton charts. 53.5800, -113.6010. Added and modelled 2026-12-26 by `tools/site_b378.py`, ahead of the order above because it is a named checkpoint: masses and heights from the 2018 LiDAR (preheater tower 83 m, silos 58 m, stacks 62 m). See `reference/B378-cement-plant/HANDOFF-T2.md`. Not compiled yet, not seen in the sim.
- [x] **W383 Whitemud / 149 Street ramp** (added 2026-12-26). 53.5123, -113.5792. Modelled 2026-12-26 by `tools/site_w383.py`; not seen in the sim.
- [x] **W385 Whitemud / Terwillegar Drive** (added 2026-12-26). 53.4825, -113.5703. Modelled 2026-12-26 by `tools/site_w385.py`; not seen in the sim.
- [x] **W386 Whitemud / 122 Street and 119 Street** (added 2026-12-26). 53.4831, -113.5412. Modelled 2026-12-26 by `tools/site_w386.py`; not seen in the sim.
- [x] **W388 Whitemud / 111 Street, with the Capital Line bridge (T129)** (added 2026-12-26). 53.4828, -113.5167. Modelled 2026-12-26 by `tools/site_w388.py`; not seen in the sim.
- [x] **W389 Whitemud / 106 Street** (added 2026-12-26). 53.4812, -113.5043. Modelled 2026-12-26 by `tools/site_w389.py`; not seen in the sim.
- [x] **W395 CPKC over Whitemud Drive** (added 2026-12-26). 53.4804, -113.4907. Modelled 2026-12-26 by `tools/site_w395.py`; not seen in the sim.
- [x] **W390 Whitemud / 99 Street** (added 2026-12-26). 53.4804, -113.4861. Modelled 2026-12-26 by `tools/site_w390.py`; not seen in the sim.
- [x] **W391 Whitemud / 97 Street** (added 2026-12-26). 53.4809, -113.4794. Modelled 2026-12-26 by `tools/site_w391.py`; not seen in the sim.
- [x] **W392 Whitemud / 91 Street** (added 2026-12-26). 53.4829, -113.4669. Modelled 2026-12-26 by `tools/site_w392.py`; not seen in the sim.
- [x] **W393 Whitemud / 86 Street** (added 2026-12-26). 53.4849, -113.4533. Modelled 2026-12-26 by `tools/site_w393.py`; not seen in the sim.
- [x] **W394 Whitemud / 34 Street** (added 2026-12-26). 53.4872, -113.3938. Modelled 2026-12-26 by `tools/site_w394.py`; not seen in the sim.
- [x] **W379 Whitemud / 184 Street footbridge** (added 2026-12-26). 53.5122, -113.6392. Modelled 2026-12-26 by `tools/site_w379.py`; not seen in the sim.
- [x] **W380 Whitemud / Arrowhead footbridge** (added 2026-12-26). 53.5121, -113.6210. Modelled 2026-12-26 by `tools/site_w380.py`; not seen in the sim.
- [x] **W381 Whitemud / 167 Street footbridge** (added 2026-12-26). 53.5121, -113.6104. Modelled 2026-12-26 by `tools/site_w381.py`; not seen in the sim.
- [x] **W382 Whitemud / 163 Street footbridge** (added 2026-12-26). 53.5120, -113.6036. Modelled 2026-12-26 by `tools/site_w382.py`; not seen in the sim.
- [x] **W384 Whitemud / Laurier footbridge** (added 2026-12-26). 53.5106, -113.5688. Modelled 2026-12-26 by `tools/site_w384.py`; not seen in the sim.
- [x] **W387 Whitemud / 45 Avenue footbridge** (added 2026-12-26). 53.4831, -113.5239. Modelled 2026-12-26 by `tools/site_w387.py`; not seen in the sim.
- [x] **Q396 Calgary Trail / 19 Avenue flyover** (added 2026-12-26). 53.4497, -113.4927. Modelled 2026-12-26 by `tools/site_q396.py`; not seen in the sim.
- [x] **B277 Assumption Catholic Parish**, 9034 95 Avenue NW. Inside Strathearn. Centre 53.532097, -113.465998 (OSM way 322971757). **Modelled 2026-12-27** by `tools/site_b277.py`, with the bell tower. Walls from Street View. Not compiled, not seen in the sim.
- [x] **B278 Strathearn United Church**, 8510 95 Avenue NW. Inside Strathearn. Centre 53.532090, -113.458713 (OSM way 322971998). **Modelled 2026-12-27** by `tools/site_b278.py`. Walls and the 23 m spire from Street View. Not compiled, not seen in the sim.
- [x] **B279 New Apostolic Church**, 8735 Connors Road NW. Outside Strathearn, 26 m from the boundary on Connors Road. Centre 53.526992, -113.462535 (OSM way 322973683). **Modelled 2026-12-27** by `tools/site_b279.py`. Not compiled, not seen in the sim.
- [x] **B280 St. Luke's Anglican Church**, 8424 95 Avenue NW. Outside Strathearn, on the corner of 95 Avenue and 85 Street. Centre 53.532074, -113.456941 (OSM way 323065223). **Modelled 2026-12-27** by `tools/site_b280.py`. Walls from Street View. Not compiled, not seen in the sim.
- [x] **B508 École Michaëlle-Jean**, 10005 84 Street NW (added 2026-12-28). Centre 53.540249, -113.455771. **Modelled 2026-12-28** by `tools/site_b508.py`. Not compiled, not seen in the sim.
- [x] **B281 Edmonton Alberta Temple** and **B282 Edmonton Riverbend Stake Centre**, 14335 and 14325 53 Avenue NW (William, 2026-12-29). Modelled 2026-12-29; they go to the Edmonton buildings package.
- [x] **B283 Calgary Alberta Temple** and **B284 Calgary Royal Oak Stake Centre**, Rocky Ridge Road NW (William, 2026-12-29). Modelled 2026-12-29; they start the Calgary buildings package.
- [x] **B285 Cargill elevator, Ervick** and **B286 Cargill canola crush plant, Camrose** (William, 2026-12-29). Modelled and seen in the sim 2026-12-29; they go to the Edmonton buildings package
- Codes B413 to B415 (houses on 85 Street) are retired: those houses are now B266.

## 9. Do not model

These were scored and rejected. They are not boxes. A later session should not pull one back up without a new fact (funding, a built span, or a photo that shows the trestle reading from the air).

- **P147 NAIT / Blatchford Market** (53.56695, -113.50909) and **P148 Blatchford Gate** (53.57695, -113.51041). Both centres fall inside the `CYXD Airport Area` polygon. Placing them would sit on the airport package. The airport package owns that ground, including a canopy.
- **T136 Walker Bridge**. Estimated 53.586, -113.515. Design only, unfunded in 2026. The centre is north of the airport polygon, so the footprint rule is not what keeps it off. If it is funded it jumps to section 2: it would sit about 0.2 km off the runway 16 centerline, 1 km north, over the Yellowhead and the CN Walker Yard. Until then there is no span, pier count, or clearance to build.
- **G118**, the old Stony Plain Road bridge. Demolished 2023. T133 replaces it.
- **B275 Sir William Place**, 8830 85 Street NW, Bonnie Doon (OSM way 558920013, centre 53.524421, -113.459017; was in section 8). The sim already draws it well enough (William, 2026-11-25), so it is not modelled. Code B275 stays retired.
- The **1913 Walterdale truss**. Demolished 2017. R307 replaces it.
- **23 Avenue** on Capital Line South. An underpass, not a viaduct.
- **Kâhasinîskâk Bridge**. Pedestrian bridge over Connors Road, built with Valley Line Southeast. Not an LRT deck. No centre in the inventory; do not invent one.
- **Capital Line Northeast** (Clareview to Gorman). No viaduct. Unfunded.
- **Capital Line South phase 2** (Heritage Valley North to Desrochers). The grade separation at Ellerslie Road has not been chosen. No bridge was found.
- **Anything past Desrochers toward CYEG.** A City Plan test reused two stop names. It did not produce a corridor or a structure.
- **Metro Line Northwest** stations (P183 132 Avenue, P184 137 Avenue, P185 145 Avenue, P186 Castle Downs, P187 127 Street, P188 137 Street, P189 Campbell Road). Street level, preliminary design only. The only elevated structure on that line is T136.
- **P182 Gorman**. 53.6218, -113.3704, estimated. Unfunded. No viaduct.
- The proposed way south of Mill Woods in `lrt-tracks.json`. Not one of the four extensions. Not drawn.
- **Z124 Mill Creek trestle**. Plotted at 53.512, -113.470. It is in the ravine. From pattern altitude it sits in the trees. It does not outrank a bridge that reads against the sky or the river. It is not S104. Ravine bridges were left as a separate set; do not grow that set from this file.
- Crossovers, sidings and tunnel storage as scenery of their own. The four LRT yards are B409 to B412.
- **Downtown Calgary's landmark bridges:** Louise, Peace, Centre Street, Reconciliation and George C. King. The sim already draws them well (William, 2026-12-29). Table in [plain-bridges.md](plain-bridges.md).
