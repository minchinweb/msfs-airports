# In-sim review of the bridges

William asked for every bridge to be looked at in the sim, one at a time (2026-12-27). This is the record, so any session can pick it up: **start at the first row marked "not checked"**, and commit after each site.

The five checks:

1. **Loads:** the model is there, with nothing pink or missing.
2. **Lines up:** the deck and road ends meet the sim's road, track or aerial, in plan and in height.
3. **No bump:** no ridge or mound of earth stands under the span or up through the deck.
4. **Side roads clear:** the embankments don't cover a side road, ramp, path or track.
5. **Palette match:** the colors sit with the sim's own, more muted ones: road like the road it joins, slopes like the grass around them, nothing that looks like plastic. (Added 2026-12-28; a blank means the site was checked before that.)

Write `ok`, `BAD` or `n/a` in each column, then the date, and what is wrong. A site with a problem has a sheet of photos, `in-sim/review/<code>.jpg`: the south side, the other side low down, from above; then one end, the other end, and along the deck. This is a review: list problems here and don't fix models while checking. Buildings, stations and houses are listed too; for those only checks 1 and 2 usually apply.

## Faults that keep coming up

Worth fixing once, in the shared code, rather than site by site:

- **Ground through the road:** approach roads and track lie almost level with the sim's ground, so patches of ground show through them (N259, Y86, R305, R310, K209, P152).
- **Slopes over the neighbours:** approach slopes spread over a road or lane beside them, or stick out as pointed fins at the abutments (R311, N258, N260).
- **Slope color:** the slopes are one flat pale green, much lighter than the ground around them, so even well-placed ones stand out.
- **Road climbs to a power line:** near a transmission line the road rears up in a steep hump beside the bridge (H50, Y85, H47E; [photos](in-sim/review/steep-roads.jpg)). The LiDAR first returns (`dsm-2018-1m.tif`) hit the wires there: at H50 the ground is 675 m, the wires 693 to 706 m and our road 693 m. `interchange.py` reads those returns for the deck; heights beyond the deck ends should come from the bare earth. `python steep.py` (in `tools/in-sim-review/`) lists every model with road too steep to be real; the first five on 2026-12-28 were Y85, H47E, H42, H50 and S105 (S105 looks fine in the sim).
- **Missing fill:** where the real road crosses a valley on fill, the sim's road can dip into the valley instead (H30). Look for this at every buried arch and culvert.
- **The sim's own bridge left standing** as a wall of ground beside or under ours (R308), or in pieces (R307).

**Fixed in the code on 2026-12-28, not yet seen in the sim:** the first five of these (except culverts other than H30), and the palette. Approach roads now stay short and dive into the ground, take their level from the bare earth beyond the deck, and end their slopes in a wall where the drop is high. The bridges to look at again are in [RECHECK.md](RECHECK.md).

## How to carry on

It runs without touching the keyboard or mouse. The sim's window can be covered but not minimized. The scripts are in `docs/edmonton-bridges/tools/in-sim-review/`; copy them to a scratch folder and run them there (they write their working files beside themselves). They need Pillow, and the paths in them are for William's main PC.

1. Start the sim and wait for the title screen (about 2 minutes). Then `python fl.py load <full path>\edmonton 30` loads a paused flight over Edmonton with no "Ready to fly" screen. Leave off the `.FLT`. Load it only once, from a fresh start: after another flight has been loaded, the camera can stay locked.
2. In the background, `python -u hold_camera.py`. It sets noon in June and holds the camera. The camera goes back to the cockpit when this stops.
3. In the background, `python -u all.py` photographs every site in this list that has no `sheets/<code>.jpg` yet (about 27 s each). A file named `hold` pauses it, and one named `stop` ends it. `python sheet.py z470` does one site.
4. Look at `sheets/<code>.jpg`; single full-size views are `sheets/<code>_<view>.jpg`. For another angle, pause the loop and use `python v.py z470 a 5`.
5. `python rec.py Z470 ooboo "what is wrong"` writes the row and commits it. The five letters are the five checks: `o` ok, `b` bad, `n` not applicable, `?` unclear.

**Photos already taken:** every site was photographed on 2026-12-28 (finished 03:47). They are in `in-sim/all-sites/` on William's main PC (2,694 images, 1.3 GB, ignored by git; keep them, some may be used as promotional pictures): `<code>.jpg` is the sheet and `<code>_<view>.jpg` a full-size view. `rec.py` reads the sheets from there. Judge those before taking new ones. Where a sheet misses the bridge (wide interchanges), `python look.py NAME LAT LON ALT 0 0 10 120 200` takes a close view of any point.

**Build being reviewed:** commit `48a3538` (everything through Z482, with the lane paint fix), compiled 2026-12-28 00:38 without errors, installed in this checkout. Rebuild and change this line if you review a later one.

**Progress:** 938 of 938 checked, 397 with a problem.

| Code | Site | Position | Loads | Lines up | No bump | Side roads clear | Palette match | Checked | Notes, photos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R306 | High Level Bridge | 53.52926, -113.51157 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: the road and the railway deck both reach their banks. [photos](in-sim/review/R306.jpg) |
| R305 | Dudley B. Menzies Bridge | 53.52975, -113.51245 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: the track bed is whole from the south portal to the bridge. |
| R307 | Walterdale Bridge | 53.52838, -113.50170 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: the 1913 truss is gone and the river is clean. The south end stops at the building site the sim's photo shows there. [photos](in-sim/review/R307.jpg) |
| R311 | Dawson Bridge | 53.54874, -113.46720 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: the slopes stay off the lane and the road. [photos](in-sim/review/R311.jpg) |
| R309 | Low Level Bridge | 53.53796, -113.48667 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| R308 | James MacDonald Bridge | 53.53578, -113.48853 | ok | **BAD** | **BAD** | ok |  | 2026-12-28 | A wall of ground stands across the whole river along the north side of the span, from the water to deck height ([close-up](in-sim/review/R308-wall.jpg)): the sim's own bridge, left over. East end: both decks stop about 10 m short of our approach roads (N260), with the sim's paler road showing in the gap. West end is good. [photos](in-sim/review/R308.jpg) |
| N258 | Grierson Hill Bridge | 53.53856, -113.48879 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: the slopes stay off the roads beside the approach. [photos](in-sim/review/N258.jpg) |
| N259 | Rossdale Road Bridge | 53.53772, -113.49313 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: no ground through the road. [photos](in-sim/review/N259.jpg) |
| N260 | Scona / Connors road bridges | 53.53641, -113.48416 | ok | ok | unclear | **BAD** |  | 2026-12-28 | The sim's own bridge still shows as a pale strip along the west side of the western deck, so the ground there needs a closer look. Pointed fins of pale green slope stick out over the path and ramp edges at the abutments. The other bridges in this interchange (Connors Road) are the sim's own. [photos](in-sim/review/N260.jpg) |
| F256 | 100 Street Funicular and footbridge | 53.53930, -113.48747 | ok | **BAD** | ok | ok |  | 2026-12-28 | The lower end of the funicular stops in trees about 45 m short of the footbridge, with nothing between them, and there is a gap in the wooden stair part-way down. The footbridge over Grierson Hill is good. [photos](in-sim/review/F256.jpg) |
| V257 | Edmonton Riverboat | 53.53962, -113.48196 | ok | ok | n/a | n/a |  | 2026-12-28 | The sim's own gangways meet it. |
| R310 | Tawatina Bridge and Valley Line ramp | 53.53945, -113.47714 | ok | **BAD** | **BAD** | ok |  | 2026-12-28 | North end: the sim's ground covers the track for about 20 m between the bridge and the tunnel portal, so grass shows inside the walls. South end: a gap of a few metres, with grass, between the bridge and the Muttart stop tracks. Nothing under the main span. [photos](in-sim/review/R310.jpg) |
| P152 | Muttart stop | 53.53642, -113.47949 | ok | ok | **BAD** | n/a |  | 2026-12-28 | The track itself doesn't show between the platforms, only the sim's ground (it looks buried), and it breaks off at both ends of the stop. Platforms, shelters and masts are good. [photos](in-sim/review/P152.jpg) |
| K209 | Valley Line track Muttart - Strathearn | 53.53281, -113.47431 | ok | ok | **BAD** | ok |  | 2026-12-28 | The track goes under the sim's ground in places on the curve south of the Muttart: slabs show, stop, and start again. Long site: only the west end and the overview were looked at closely, so walk the rest when fixing it. [photos](in-sim/review/K209.jpg) |
| B254 | Muttart Conservatory | 53.53522, -113.47729 | ok | ok | n/a | n/a |  | 2026-12-28 |  |
| R316 | Beverly Bridge | 53.57094, -113.37318 | ok | ok | ok | ok |  | 2026-12-28 |  |
| R317 | Clover Bar Bridge | 53.57205, -113.37197 | ok | ok | ok | ok |  | 2026-12-28 | Minor: a strip of grass about 1 m wide shows across the joint at the east end. |
| R318 | Clover Bar Railway Bridge | 53.57308, -113.37100 | ok | ok | ok | ok |  | 2026-12-28 | Minor: bare ground for about 15 m between the east abutment and where the next rails start. |
| R302 | Quesnell Bridge | 53.50626, -113.56665 | ok | ok | ok | ok |  | 2026-12-28 |  |
| W337 | Fox Drive Campbell Bridge | 53.50314, -113.56088 | ok | ok | ok | ok |  | 2026-12-28 | Cosmetic: under the deck the sim's aerial shows the old road, so the creek and path stop at the edges of the bridge. |
| Y86 | Bremner Cloverleaf | 53.57020, -113.24610 | ok | ok | **BAD** | ok |  | 2026-12-28 | Bridges and ramps line up. On both approaches the road surface and the pale slopes show only in patches, with the sim's ground through the rest. [photos](in-sim/review/Y86.jpg) |
| H52 | Sherwood Park Cloverleaf | 53.51300, -113.34400 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: all three bridges and their approaches are whole; a small notch of ground at the ends of the flyover ramp. |
| H39 | Henday / Yellowhead west | 53.57400, -113.66200 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: decks and ramps are whole; small notches of ground at a few deck ends. |
| H27 | Henday / Calgary Trail / Gateway | 53.43650, -113.49100 | ok | ok | **BAD** | ok |  | 2026-12-28 | Decks and flyovers line up. Approach roads and slopes show only in scraps through the sim's ground, including loose triangles of pale slope on open grass. Big site: the origin and overviews were looked at, not every ramp. [photos](in-sim/review/H27.jpg) |
| H28 | Blackmud Creek arches | 53.43490, -113.51340 | ok | ok | **BAD** | ok |  | 2026-12-28 | The arches and all the decks line up, and the ravine is open under them. Loose scraps of our road and pale slope lie on the sim's ground beside the approaches. Cosmetic: the aerial's road is draped down into the ravine. [photos](in-sim/review/H28.jpg) |
| T127 | Davies guideway and station | 53.50030, -113.44860 | ok | ok | ok | ok |  | 2026-12-28 | The guideway, station and both car parks sit well. Seen in overview; not every pier was looked at close up. |
| H30 | Whitemud Creek arch | 53.42860, -113.56300 | ok | **BAD** | ok | ok |  | 2026-12-28 | SERIOUS: the sim's ground has no fill here. Both carriageways of the Henday dip down into the creek valley, and the arch, which should be buried under the freeway, stands exposed right across them. It needs road surface and fill over the arch, or raised ground. [photos](in-sim/review/H30.jpg) |
| B262 | Holyrood Gardens tower | 53.52574, -113.45652 | ok | ok | n/a | n/a |  | 2026-12-28 |  |
| B276 | Latter-day Saints church, 85 Street | 53.52586, -113.45845 | ok | ok | n/a | n/a |  | 2026-12-28 |  |
| H38 | Henday / Stony Plain Road | 53.54000, -113.65900 | ok | ok | **BAD** | ok |  | 2026-12-28 | The bridges line up. Our approach roads show only as long slivers through the sim's road, and the pale slopes stand out beside the ramps. [photos](in-sim/review/H38.jpg) |
| H50 | Henday / Yellowhead east | 53.57000, -113.34500 | ok | **BAD** | ok | ok |  | 2026-12-28 | SERIOUS: the east flyover's approach road climbs about 18 m up a steep wedge beside a power pylon (the LiDAR hit the wires); see [steep roads](in-sim/review/steep-roads.jpg). The decks themselves sit well. [photos](in-sim/review/H50.jpg) |
| H282 | Henday / Petroleum Way | 53.55870, -113.34440 | ok | **BAD** | ok | ok |  | 2026-12-28 | Approach roads show only in patches. [photos](in-sim/review/H282.jpg) |
| Y82 | Yellowhead / 17 Street | 53.57000, -113.36310 | ok | **BAD** | ok | ok |  | 2026-12-28 | The south approach road is half buried along its west edge; decks fine. [photos](in-sim/review/Y82.jpg) |
| Y83 | Yellowhead at Broadmoor | 53.57000, -113.32800 | ok | **BAD** | ok | ok |  | 2026-12-28 | Decks fine; slivers of our road show through the Yellowhead; large pale slopes. [photos](in-sim/review/Y83.jpg) |
| Y84 | Highway 16 / Sherwood Drive | 53.57030, -113.29540 | ok | **BAD** | ok | ok |  | 2026-12-28 | Approach roads show only in patches, half of one carriageway each side. [photos](in-sim/review/Y84.jpg) |
| Y85 | Yellowhead / Clover Bar Road | 53.57000, -113.27100 | ok | **BAD** | ok | ok |  | 2026-12-28 | SERIOUS: both Yellowhead carriageways go over a hump just east of the bridge, and a ramp north of it has another, under a power line; see [steep roads](in-sim/review/steep-roads.jpg). [photos](in-sim/review/Y85.jpg) |
| Y69 | CN over Yellowhead at 164 Street | 53.57600, -113.60440 | ok | ok | ok | ok |  | 2026-12-28 |  |
| Y73 | CN over Yellowhead at 121 Street | 53.58070, -113.53060 | ok | ok | ok | ok |  | 2026-12-28 | The west track bed has no rails on it and ends abruptly. |
| Y78 | Yellowhead / Santa Rosa | 53.57837, -113.44900 | ok | **BAD** | ok | ok |  | 2026-12-28 | The deck is wider than the banks: the CN tracks stop at a bare wall at the south edge, and the LRT track stands on a box above the ground. [photos](in-sim/review/Y78.jpg) |
| Y66 | 184 Street over CN at 118 Avenue | 53.56990, -113.64010 | ok | **BAD** | ok | unclear |  | 2026-12-28 | Ragged road ends; a slope crosses the path on the north side. [photos](in-sim/review/Y66.jpg) |
| Y80 | CN over 50 Street | 53.58353, -113.41830 | ok | ok | ok | ok |  | 2026-12-28 |  |
| H54 | Highway 14 / Henday | 53.45200, -113.34100 | ok | **BAD** | ok | **BAD** |  | 2026-12-28 | Approach roads show in patches; the slopes under the two west bridges cover part of the ramp below. [photos](in-sim/review/H54.jpg) |
| L113 | Highway 14 / Highway 21 | 53.44680, -113.24610 | ok | **BAD** | ok | ok |  | 2026-12-28 | Highway 14/21 approach shows only in patches for about 150 m each side. [photos](in-sim/review/L113.jpg) |
| R319 | Henday northeast river bridges | 53.60823, -113.35388 | ok | **BAD** | ok | ok |  | 2026-12-28 | The deck ends stand a little above the road, and a piece of the sim's own bridge deck is left on the west approach. [photos](in-sim/review/R319.jpg) |
| R312 | Capilano Bridge | 53.55575, -113.43878 | ok | ok | ok | ok |  | 2026-12-28 |  |
| C120 | 106 Avenue over Capilano Drive | 53.54930, -113.43870 | ok | ok | ok | ok |  | 2026-12-28 | One stray pale patch of slope south-east of the bridge. |
| C121 | Ada Boulevard flyover | 53.56020, -113.44270 | ok | ok | ok | ok |  | 2026-12-28 | Two stray pale patches of slope in the trees south of the bridge. |
| C122 | 112 Avenue over Capilano Drive | 53.56290, -113.44650 | ok | ok | ok | ok |  | 2026-12-28 |  |
| C123 | Grant Moellmann Bridge | 53.57540, -113.45300 | ok | ok | ok | ok |  | 2026-12-28 | Large pale slopes; ragged road ends. |
| R321 | Highway 15 North Saskatchewan River bridges, Fort Saskatchewan | 53.70656, -113.23483 | ok | **BAD** | ok | ok | **BAD** | 2026-12-28 | Both deck ends stop in a wall a little above the road, with no approach. Dark deck against an almost white road. [photos](in-sim/review/R321.jpg) |
| M112 | 99 Avenue over Highway 15, Fort Saskatchewan | 53.70220, -113.22700 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach roads show only in patches either side of the deck. [photos](in-sim/review/M112.jpg) |
| H53 | Henday / Whitemud Drive east | 53.48290, -113.34280 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach roads show in long slivers; bright lime slopes at the abutments. [photos](in-sim/review/H53.jpg) |
| R323 | Vinca Bridge, Highway 38 | 53.88770, -112.97374 | ok | **BAD** | **BAD** | ok | **BAD** | 2026-12-28 | Both approaches end in a step above the road, with the sim's ground (olive) through the slopes and the road end. Lime slopes. [photos](in-sim/review/R323.jpg) |
| R322 | CN bridge west of Scotford | 53.76126, -113.17099 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Steel a bright orange, concrete almost white. [photos](in-sim/review/R322.jpg) |
| T134 | Blackmud Creek LRT bridge | 53.44545, -113.51719 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z408 | 111 Street / Blackmud Creek | 53.44536, -113.51671 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Road ends line up. Dark deck against a pale road. [photos](in-sim/review/Z408.jpg) |
| B409 | D.L. MacDonald Yard | 53.59599, -113.42063 | ok | ok | n/a | n/a | ok | 2026-12-28 |  |
| B410 | Gerry Wright Operations and Maintenance Facility | 53.48686, -113.43944 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Colors are right now. The yard tracks still show only in patches through the ground. [photos](in-sim/review/B410.jpg) |
| B411 | Lewis Farms Storage Facility | 53.52149, -113.66446 | ok | ok | n/a | n/a | **BAD** | 2026-12-29 | The yard surface is still a flat cream, a little brighter than the ground around it. [photos](in-sim/review/B411.jpg) |
| B412 | Llew Lawrence Operations and Maintenance Facility | 53.43038, -113.54071 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Yard surface a flat bright cream, dark access road, white roofs. [photos](in-sim/review/B412.jpg) |
| B271 | Rossdale Power Plant | 53.52945, -113.49865 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Roofs a flat bright cream; brick brighter than the brick around it. [photos](in-sim/review/B271.jpg) |
| B263 | Bonnie Doon ambulance station | 53.52410, -113.45765 | ok | ok | n/a | n/a | ok | 2026-12-28 |  |
| B264 | TELUS building and mast, Bonnie Doon | 53.52410, -113.45765 | ok | ok | n/a | n/a | ok | 2026-12-28 |  |
| B265 | Idylwylde library and Bonnie Doon Health Centre | 53.52410, -113.45765 | ok | ok | n/a | n/a | ok | 2026-12-28 |  |
| B268 | McNally High School | 53.54855, -113.45903 | ok | ok | n/a | n/a | ok | 2026-12-28 | Roofs very white. |
| B269 | Catholic Pastoral Centre | 53.54074, -113.45788 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Roof a flat bright cream. [photos](in-sim/review/B269.jpg) |
| B277 | Assumption Catholic Parish | 53.53214, -113.46615 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Roof a flat bright green; hall roof bright cream. [photos](in-sim/review/B277.jpg) |
| B278 | Strathearn United Church | 53.53208, -113.45876 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Brick a bright red; roof cream and white. [photos](in-sim/review/B278.jpg) |
| B279 | New Apostolic Church | 53.52700, -113.46257 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Walls a bright orange. [photos](in-sim/review/B279.jpg) |
| B280 | St. Luke's Anglican Church | 53.53209, -113.45694 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Roof bright cream; blue posts strong. [photos](in-sim/review/B280.jpg) |
| B266 (was B413) | Houses, 85 Street west side, 92 to 95 Avenue | 53.52909, -113.45801 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | White, cream and orange roofs much brighter than the sim's grey-brown ones. [photos](in-sim/review/B413.jpg) |
| B266 (was B414) | Houses, 85 Street west side, 95 to 98 Avenue | 53.53394, -113.45743 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Orange, cream and white roofs stand out from the sim's. [photos](in-sim/review/B414.jpg) |
| B266 (was B415) | Houses, 85 Street east side, 95 to 98 Avenue | 53.53457, -113.45607 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Orange, cream and white roofs stand out from the sim's. [photos](in-sim/review/B415.jpg) |
| R284 | Old Icefields Parkway bridge, 1938 | 52.17251, -117.06393 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| R285 | Old Icefields Parkway bridge, 1939 | 52.17204, -117.05806 | ok | **BAD** | ok | ok | n/a | 2026-12-28 | Mostly buried: only one parapet and a corner of the deck stand out of the ground, beside the track the sim draws. [photos](in-sim/review/R285.jpg) |
| R286 | Track bridge near the Weeping Wall | 52.12097, -116.98383 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Timber deck a bright orange. [photos](in-sim/review/R286.jpg) |
| R288 | Bighorn Dam intake walkway | 52.31000, -116.32709 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Concrete almost pure white. The sim's own walkway lies in the water beside it. [photos](in-sim/review/R288.jpg) |
| T135 | Anthony Henday Drive LRT bridge | 53.43480, -113.52493 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again: the bridge is there, arches and track line up, banks blend in. |
| T131 | 87 Avenue elevated guideway and stations | 53.52050, -113.62000 | ok | ok | ok | ok | ok | 2026-12-28 | Seen in overview and at both ends. |
| H37 | 87 Avenue over Anthony Henday Drive, with the LRT bridge (T132) | 53.52280, -113.65920 | ok | ok | **BAD** | **BAD** | **BAD** | 2026-12-28 | Approach roads show in patches; pointed lime slopes stand out at all four corners and cover the grass beside the ramps. [photos](in-sim/review/H37.jpg) |
| Y71 | Yellowhead / St. Albert Trail | 53.58110, -113.55700 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Two lime slope fins; dark deck against a pale road. [photos](in-sim/review/Y71.jpg) |
| Y70 | Yellowhead / 156 Street | 53.57980, -113.59100 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes along the north side of both approaches. [photos](in-sim/review/Y70.jpg) |
| Y68 | Yellowhead / 170 Street | 53.57420, -113.61530 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime fins at the railway bridge's corners. [photos](in-sim/review/Y68.jpg) |
| Y67 | Yellowhead / 178 Street | 53.57190, -113.63120 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Ragged road ends where the ground comes through; loose lime slopes. [photos](in-sim/review/Y67.jpg) |
| Y65 | Yellowhead / 184 Street | 53.57270, -113.63930 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes on the south side. [photos](in-sim/review/Y65.jpg) |
| Y75 | Yellowhead / 97 Street | 53.58143, -113.49212 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | The sim's ground covers the middle lanes of the lid. [photos](in-sim/review/Y75.jpg) |
| Y76 | Yellowhead / 82 Street | 53.58222, -113.46732 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | The sim's ground covers a wedge of the lid's road. [photos](in-sim/review/Y76.jpg) |
| Y77 | Yellowhead / Wayne Gretzky Drive | 53.58055, -113.45298 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Two patches of the sim's ground through the lid's road. [photos](in-sim/review/Y77.jpg) |
| Y79 | Yellowhead / 50 Street | 53.58240, -113.41830 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach roads end ragged and are half covered at the east end; lime slopes. [photos](in-sim/review/Y79.jpg) |
| Y81 | Yellowhead / Victoria Trail | 53.57480, -113.38360 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | South approaches half covered; large flat lime slopes beside the railway bridge (Y80's neighbour) and fins at the corners. Railway ties bright orange. [photos](in-sim/review/Y81.jpg) |
| H281 | Henday / 34 Avenue | 53.46520, -113.34410 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Dark deck against an almost white road. [photos](in-sim/review/H281.jpg) |
| H51 | Henday / Baseline Road | 53.54040, -113.34270 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach roads show in slivers; lime spikes at every corner. [photos](in-sim/review/H51.jpg) |
| H49 | Henday / Aurum Road | 53.58720, -113.34530 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | East approach shows as one long sliver; lime slopes at the corners. [photos](in-sim/review/H49.jpg) |
| H48 | Henday / 153 Avenue | 53.61720, -113.35930 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slope inside the south-east loop, smaller ones at the corners. [photos](in-sim/review/H48.jpg) |
| H47E | Henday over Victoria Trail and CN | 53.62720, -113.37520 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: the hump is gone and the lanes run level past the CN bridge. |
| H47 | Henday / Manning Drive | 53.63450, -113.39430 | ok | ok | **BAD** | **BAD** | **BAD** | 2026-12-28 | Ramps show in patches, and lime slopes lie in loose pieces along the whole ring, some over the ramp edges. [photos](in-sim/review/H47.jpg) |
| W343 | Whitemud Drive / 17 Street | 53.48220, -113.36640 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach roads show in long slivers for about 300 m; the lime slope reaches the path at the east end. [photos](in-sim/review/W343.jpg) |
| Y87 | Highway 16 / Highway 824 | 53.57000, -113.14790 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | East approach shows as slivers beside the sim's road; big lime slopes both sides. [photos](in-sim/review/Y87.jpg) |
| D115 | Highway 28 / Highway 28A | 53.84430, -113.32200 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up well. Big flat lime slopes along both approaches. [photos](in-sim/review/D115.jpg) |
| S104 | Mill Creek Bridge | 53.51803, -113.47338 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Dark deck; one lime scrap at the west end. [photos](in-sim/review/S104.jpg) |
| S106 | Sherwood Park Freeway / Argyll Road | 53.51596, -113.43113 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large lime slopes in loose pieces. [photos](in-sim/review/S106.jpg) |
| S344 | CPKC over Sherwood Park Freeway | 53.51481, -113.42482 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | West track approach stops ragged, ground through the track at both ends. Ties bright orange, ballast pinkish. [photos](in-sim/review/S344.jpg) |
| S105 | Sherwood Park Freeway / 50 Street | 53.51434, -113.41844 | ok | ok | ok | ok |  | 2026-12-28 | A sliver of our road shows in the junction west of the bridge. |
| Z126 | 50 Street rail overpass | 53.51813, -113.41848 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | The south ends of the approaches are ragged; median a flat lime strip. [photos](in-sim/review/Z126.jpg) |
| S345 | Sherwood Park Freeway / 34 Street and CN | 53.51713, -113.39010 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes on both sides of the railway bridge. The bridge at 34 Street seen in overview. [photos](in-sim/review/S345.jpg) |
| S107 | Sherwood Park Freeway / 17 Street | 53.51715, -113.36913 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach roads show in slivers; lime spikes at the corners. [photos](in-sim/review/S107.jpg) |
| R304 | Groat Bridge | 53.53683, -113.53884 | ok | **BAD** | ok | ok | **BAD** | 2026-12-28 | Both ends: our grass ground cover is laid over the sim's road, so a strip of grass about 10 m wide separates the bridge from Groat Road. Needs approach roads. [photos](in-sim/review/R304.jpg) |
| G347 | Groat Road / Victoria Park Road | 53.53993, -113.53810 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up well; dark deck against a pale road. [photos](in-sim/review/G347.jpg) |
| G116 | Emily Murphy Park Road / Groat Road | 53.53220, -113.53812 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up well; dark deck, islands almost pure white. [photos](in-sim/review/G116.jpg) |
| G117 | 102 Avenue / Groat Road | 53.54301, -113.54033 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, lime fins. [photos](in-sim/review/G117.jpg) |
| Z125 | Wellington Bridge | 53.54305, -113.54803 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, lime fins. [photos](in-sim/review/Z125.jpg) |
| T133 | Stony Plain Road / Groat Road | 53.54785, -113.54592 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; ties bright orange, lime fin at the east end. [photos](in-sim/review/T133.jpg) |
| G119 | 107 Avenue / Groat Road | 53.55098, -113.54976 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck against a pale road. [photos](in-sim/review/G119.jpg) |
| H40 | Henday / Ray Gibbon Drive | 53.59140, -113.64620 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Dark deck against an almost white road; small lime scraps. [photos](in-sim/review/H40.jpg) |
| H41 | Henday / 137 Avenue and CN | 53.60060, -113.63000 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach roads show as a row of teeth along both carriageways between the two bridges. [photos](in-sim/review/H41.jpg) |
| H42 | Henday / St. Albert Trail | 53.61700, -113.60060 | ok | **BAD** | ok | ok |  | 2026-12-28 | The south-east end stands above the sim's road and drops to it off a short ledge; big pale slopes; see [steep roads](in-sim/review/steep-roads.jpg). [photos](in-sim/review/H42.jpg) |
| H43 | Henday / Campbell Road, 142 Street and CN | 53.63100, -113.57100 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach slivers beside the west bridges; lime fins. [photos](in-sim/review/H43.jpg) |
| H44 | Henday / 127 Street | 53.63910, -113.54530 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Dark deck against a pale road; small lime fins. [photos](in-sim/review/H44.jpg) |
| H45 | Henday / 97 Street | 53.64690, -113.49140 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime slopes at the corners. [photos](in-sim/review/H45.jpg) |
| D114 | Highway 28 / 195 Avenue | 53.65790, -113.49860 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Loose lime slopes on both approaches. [photos](in-sim/review/D114.jpg) |
| H46 | Henday / 66 Street | 53.64640, -113.43900 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Approach road shows in teeth on both sides; lime slopes at the corners. [photos](in-sim/review/H46.jpg) |
| Q102 | Highway 2 / Highway 37 | 53.71620, -113.64000 | ok | ok | ok | ok | **BAD** | 2026-12-28 | One stray lime patch far out on the east side. [photos](in-sim/review/Q102.jpg) |
| Q346 | Highway 37 / Sturgeon River | 53.71587, -113.55326 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Track approaches show in patches; very large flat lime slopes; ties bright orange. The road bridge seen in overview only. [photos](in-sim/review/Q346.jpg) |
| Q103 | Highway 2 / Highway 642 | 53.80180, -113.66120 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark approaches with large flat lime slopes. [photos](in-sim/review/Q103.jpg) |
| H348 | Henday / 170 Street | 53.60890, -113.61500 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large lime slopes in loose pieces. [photos](in-sim/review/H348.jpg) |
| Q349 | Highway 2 / CN, Morinville | 53.79650, -113.66120 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; very large flat lime slopes. [photos](in-sim/review/Q349.jpg) |
| H350 | Henday / 82 Street | 53.64700, -113.46740 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Small lime slopes at the corners. [photos](in-sim/review/H350.jpg) |
| B378 | Cement Plant | 53.58000, -113.60100 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Every building almost pure white. [photos](in-sim/review/B378.jpg) |
| R298 | Henday southwest river bridges | 53.45980, -113.61530 | ok | **BAD** | ok | **BAD** | **BAD** | 2026-12-28 | SERIOUS: our grass ground cover is laid over both Henday carriageways for about 100 m at each end, so the bridges end in grass. Needs approach roads, or the cover taken off the road. [photos](in-sim/review/R298.jpg) |
| H36 | Henday / Whitemud west | 53.51410, -113.65850 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime fins at each bridge; dark decks. [photos](in-sim/review/H36.jpg) |
| W333 | Whitemud / 178 Street | 53.51210, -113.63000 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/W333.jpg) |
| W334 | Whitemud / 170 Street | 53.51220, -113.61530 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark decks, small lime fins. [photos](in-sim/review/W334.jpg) |
| W335 | Whitemud / 159 Street | 53.51200, -113.59670 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/W335.jpg) |
| W336 | Whitemud / 156 Street | 53.51200, -113.59040 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck. [photos](in-sim/review/W336.jpg) |
| W383 | Whitemud / 149 Street ramp | 53.51230, -113.57920 | ok | ok | ok | ok | **BAD** | 2026-12-28 | One stray lime slope at the east end. [photos](in-sim/review/W383.jpg) |
| W338 | Whitemud / 53 Avenue | 53.49040, -113.57200 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/W338.jpg) |
| W385 | Whitemud / Terwillegar Drive | 53.48250, -113.57030 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | South carriageway's west approach ends ragged; dark decks. [photos](in-sim/review/W385.jpg) |
| W339 | Whitemud / Rainbow Valley | 53.48270, -113.55470 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime slopes at all corners. Cosmetic: the sim's road is draped down into the valley under the bridge. [photos](in-sim/review/W339.jpg) |
| W386 | Whitemud / 122 Street and 119 Street | 53.48310, -113.54120 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/W386.jpg) |
| W388 | Whitemud / 111 Street, with the Capital Line bridge (T129) | 53.48280, -113.51670 | ok | ok | ok | ok |  | 2026-12-28 |  |
| W389 | Whitemud / 106 Street | 53.48120, -113.50430 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/W389.jpg) |
| W340 | Whitemud / Calgary Trail and Gateway Boulevard | 53.48050, -113.49430 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark decks, lime fins. [photos](in-sim/review/W340.jpg) |
| W395 | CPKC over Whitemud Drive | 53.48040, -113.49070 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up. Ties bright orange. [photos](in-sim/review/W395.jpg) |
| W390 | Whitemud / 99 Street | 53.48040, -113.48610 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, lime fins. [photos](in-sim/review/W390.jpg) |
| W391 | Whitemud / 97 Street | 53.48090, -113.47940 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck. [photos](in-sim/review/W391.jpg) |
| W392 | Whitemud / 91 Street | 53.48290, -113.46690 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck. [photos](in-sim/review/W392.jpg) |
| W393 | Whitemud / 86 Street | 53.48490, -113.45330 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck. [photos](in-sim/review/W393.jpg) |
| W341 | Whitemud / 66 Street, with the Valley Line bridge (T128) | 53.48520, -113.44260 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; LRT ties bright orange, dark deck. [photos](in-sim/review/W341.jpg) |
| W342 | Whitemud / 50 Street | 53.48730, -113.41820 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, median almost pure white. [photos](in-sim/review/W342.jpg) |
| W394 | Whitemud / 34 Street | 53.48720, -113.39380 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, lime fins. [photos](in-sim/review/W394.jpg) |
| W379 | Whitemud / 184 Street footbridge | 53.51220, -113.63920 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| W380 | Whitemud / Arrowhead footbridge | 53.51210, -113.62100 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| W381 | Whitemud / 167 Street footbridge | 53.51210, -113.61040 | ok | **BAD** | ok | ok | n/a | 2026-12-28 | West ramp: a gap of about 8 m between the landing and the lower piece of ramp. [photos](in-sim/review/W381.jpg) |
| W382 | Whitemud / 163 Street footbridge | 53.51200, -113.60360 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| W384 | Whitemud / Laurier footbridge | 53.51060, -113.56880 | ok | ok | ok | ok | ok | 2026-12-28 | West end stops in trees; no path there in the sim. |
| W387 | Whitemud / 45 Avenue footbridge | 53.48310, -113.52390 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Q96 | QE2 / Airport Road | 53.30880, -113.54890 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again: ours now shows, whole and on its road. |
| R297 | Devon Bridge | 53.37020, -113.75220 | ok | **BAD** | ok | **BAD** | **BAD** | 2026-12-28 | SERIOUS: our grass ground cover is laid over both carriageways for about 90 m at each end, with only scraps of our approach roads above it. [photos](in-sim/review/R297.jpg) |
| H33 | Henday / Wedgewood Creek | 53.47090, -113.64720 | ok | ok | ok | ok | **BAD** | 2026-12-28 | One large lime slope hangs off the south-west corner. [photos](in-sim/review/H33.jpg) |
| H29 | Henday / 111 Street | 53.43470, -113.51950 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large loose lime slopes on the north side. [photos](in-sim/review/H29.jpg) |
| H31 | Henday / Terwillegar Drive | 53.44420, -113.60020 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/H31.jpg) |
| H32 | Henday / 184 Street (Cameron Heights Drive) | 53.46660, -113.63150 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; lime slope at the south-east corner. [photos](in-sim/review/H32.jpg) |
| H34 | Henday / Lessard Road | 53.48000, -113.65840 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/H34.jpg) |
| H35 | Henday / Callingwood Road (62 Avenue) | 53.49430, -113.65910 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/H35.jpg) |
| H55 | Henday / 17 Street | 53.43850, -113.36900 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; lime slope at the south-east corner. [photos](in-sim/review/H55.jpg) |
| H56 | Henday / 50 Street | 53.43560, -113.41800 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, thin lime fins. [photos](in-sim/review/H56.jpg) |
| H57 | Henday / 91 Street | 53.43750, -113.46680 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, thin lime fins. [photos](in-sim/review/H57.jpg) |
| H283 | Henday / 34 Street | 53.43550, -113.39430 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, thin lime fins. [photos](in-sim/review/H283.jpg) |
| Q97 | QE2 / Highway 19 | 53.33790, -113.54890 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again: ours now shows, both decks whole and on their roads. |
| Q100 | Calgary Trail / Ellerslie Road | 53.42480, -113.49310 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, lime slopes at the corners. [photos](in-sim/review/Q100.jpg) |
| Q101 | Calgary Trail / 23 Avenue | 53.45390, -113.49210 | ok | ok | ok | **BAD** | ok | 2026-12-29 | The wedge of fill between the two bridges is still there, now green. A ramp climbs to 23 Avenue here on a bank that the sim's ground lacks, so its cars drive into the fill. Needs the ramp modelled. [photos](in-sim/review/Q101.jpg) |
| Q396 | Calgary Trail / 19 Avenue flyover | 53.44970, -113.49270 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ends stop square on the sim's road; dark deck and approaches. [photos](in-sim/review/Q396.jpg) |
| Q94 | QE2 / 50 Avenue and Black Gold Drive, Leduc | 53.26130, -113.56280 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large lime slopes at both bridges. Seen in overview. [photos](in-sim/review/Q94.jpg) |
| Q99 | QE2 / 41 Avenue SW | 53.39640, -113.51020 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime slopes at the flyover and the rail bridge; dark decks. Seen in overview. [photos](in-sim/review/Q99.jpg) |
| R303 | Hawrelak / Buena Vista Footbridge | 53.52270, -113.54690 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Truss a bright orange-red. [photos](in-sim/review/R303.jpg) |
| R300 | Terwillegar Park Footbridge | 53.48120, -113.59820 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Deck and landings pure white. [photos](in-sim/review/R300.jpg) |
| R301 | Fort Edmonton Footbridge | 53.49530, -113.59040 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Deck and landings almost pure white. [photos](in-sim/review/R301.jpg) |
| R313 | Capilano Footbridge | 53.56330, -113.41930 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Deck almost white, rails bright orange. A strip of yellow-green ground cover shows beside the deck. [photos](in-sim/review/R313.jpg) |
| R314 | Ainsworth Dyer Footbridge | 53.55500, -113.39830 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Truss bright orange; a strip of yellow-green ground cover shows beside the deck. [photos](in-sim/review/R314.jpg) |
| R315 | Rundle Park Footbridge | 53.56310, -113.37940 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Deck almost white, rails bright orange; yellow-green ground cover beside the deck. East end stops in trees. [photos](in-sim/review/R315.jpg) |
| Y64 | Highway 16 / Winterburn Road | 53.57030, -113.68910 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; lime slope at the south-east corner. [photos](in-sim/review/Y64.jpg) |
| A111 | Highway 16A / Winterburn Road | 53.54120, -113.68870 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large loose lime slopes. [photos](in-sim/review/A111.jpg) |
| Y63 | Highway 16 / Highway 60 | 53.56980, -113.76330 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large loose lime slopes. [photos](in-sim/review/Y63.jpg) |
| A110 | Highway 16A / Highway 60 | 53.54130, -113.76260 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large loose lime slopes. [photos](in-sim/review/A110.jpg) |
| Y62 | Highway 16 / Highway 44 | 53.57030, -113.80910 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large loose lime slopes. [photos](in-sim/review/Y62.jpg) |
| A109 | Highway 16A over CN | 53.54340, -113.83470 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large loose lime slopes. [photos](in-sim/review/A109.jpg) |
| Y61 | Highway 16 / Century Road | 53.56970, -113.88540 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark road and large lime slopes. [photos](in-sim/review/Y61.jpg) |
| Y60 | Highway 16 / Jennifer Heil Way | 53.56960, -113.93380 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark road and large lime slopes. [photos](in-sim/review/Y60.jpg) |
| Y59 | Highway 16 / Highway 779 | 53.56970, -114.00030 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark road and large lime slopes. [photos](in-sim/review/Y59.jpg) |
| A108 | Highway 16A / Highway 779 | 53.54120, -114.00190 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark road, large lime slopes. [photos](in-sim/review/A108.jpg) |
| Y58 | Highway 16 / Highway 43 | 53.57020, -114.22140 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark approaches and large lime slopes. [photos](in-sim/review/Y58.jpg) |
| Q92 | Highway 2 / Township Road 490 | 53.19220, -113.59820 | unclear | ok | ok | ok | **BAD** | 2026-12-28 | The first photo shows no deck (probably taken before it loaded; the others show it). Large loose lime slopes. [photos](in-sim/review/Q92.jpg) |
| M351 | Highway 15 (Manning Drive) over CN | 53.65290, -113.38090 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; large loose lime slopes. [photos](in-sim/review/M351.jpg) |
| L355 | Highway 21 over CPKC | 53.60450, -113.24570 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; large loose lime slopes. [photos](in-sim/review/L355.jpg) |
| D357 | Highway 825 / Sturgeon River | 53.78720, -113.22330 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck. [photos](in-sim/review/D357.jpg) |
| Q358 | St. Albert Trail / Sturgeon River | 53.63680, -113.62390 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck with ragged ends. [photos](in-sim/review/Q358.jpg) |
| Q359 | St. Albert Trail / Sir Winston Churchill Avenue | 53.63210, -113.62240 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck. [photos](in-sim/review/Q359.jpg) |
| Z361 | Ray Gibbon Drive / Sturgeon River | 53.61960, -113.65700 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; lime fins at the corners. [photos](in-sim/review/Z361.jpg) |
| Z362 | Boudreau Road / Sturgeon River | 53.64750, -113.61380 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck. [photos](in-sim/review/Z362.jpg) |
| Z368 | Victoria Trail / Kennedale Ravine | 53.58590, -113.38450 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, lime slope at the south-west corner. [photos](in-sim/review/Z368.jpg) |
| Z369 | 137 Avenue over CN and LRT | 53.59780, -113.41790 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large loose lime slopes, ragged road ends. [photos](in-sim/review/Z369.jpg) |
| Z370 | 50 Street over CN and LRT | 53.60010, -113.41440 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Loose lime slivers beside the approaches. [photos](in-sim/review/Z370.jpg) |
| L416 | CN over Highway 21 | 53.56550, -113.24680 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | Ballast pinkish beige and ties orange; the sim's track is grey. [photos](in-sim/review/L416.jpg) |
| Z417 | CN over Range Road 225 | 53.55400, -113.22250 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z417.jpg) |
| Z418 | CN over Township Road 530 | 53.54150, -113.13140 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z418.jpg) |
| Z419 | Main Street, Ardrossan | 53.55280, -113.14070 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: road whole over the culvert. |
| Y420 | CN over Highway 16, Bremner | 53.57050, -113.25610 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | Ties orange. [photos](in-sim/review/Y420.jpg) |
| Z421 | CN yard over 97 Street | 53.58360, -113.49200 | ok | **BAD** | **BAD** | n/a | **BAD** | 2026-12-28 | SERIOUS: the sim's ground covers the middle of the deck, so only the two ends of it show. Plain pinkish beige deck. [photos](in-sim/review/Z421.jpg) |
| Z422 | Range Road 231 over CN | 53.57450, -113.26860 | ok | ok | ok | ok | **BAD** | 2026-12-28 | New embankment is right but a flat bright lime; dark road. [photos](in-sim/review/Z422.jpg) |
| Z423 | Range Road 224 over CN | 53.55550, -113.19700 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: gravel approaches, deck in the new timber colour. |
| Z424 | Baseline Road over CN | 53.54110, -113.38030 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | The ground shows through the approaches in large patches between the two bridges. [photos](in-sim/review/Z424.jpg) |
| Z425 | CN bridge east of Fort Saskatchewan | 53.76590, -113.07300 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z425.jpg) |
| M427 | Highway 15 and CN over Beaverhill Creek | 53.68250, -112.58500 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; ballast pinkish beige, ties orange, dark road, lime slopes. [photos](in-sim/review/M427.jpg) |
| Z428 | CN over Irvine Creek | 53.37170, -113.28670 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | Ties orange, one lime slope; mostly hidden by trees. [photos](in-sim/review/Z428.jpg) |
| Z429 | CN bridge northwest of Camrose | 53.07120, -112.86440 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast nearly white, ties orange, lime slopes; the sim's track is dark grey. [photos](in-sim/review/Z429.jpg) |
| Z430 | CN bridge north of Camrose | 53.06040, -112.83630 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast nearly white, ties orange. [photos](in-sim/review/Z430.jpg) |
| Z431 | CN over 48 Avenue, Camrose | 53.01800, -112.81220 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast pinkish beige, ties orange; deck is much wider than the track beside it. [photos](in-sim/review/Z431.jpg) |
| Z432 | CN over 50 Street, Camrose | 53.00770, -112.82210 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast nearly white, ties orange, lime slopes. [photos](in-sim/review/Z432.jpg) |
| Z433 | Camrose Drive over CN, and the CN trestle | 52.99850, -112.83270 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Trestle and road line up; large flat lime fill between the trestle spans, orange ties. [photos](in-sim/review/Z433.jpg) |
| Z434 | CN over Stoney Creek, Camrose 1 | 52.99000, -112.83710 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast nearly white, large flat lime slopes. [photos](in-sim/review/Z434.jpg) |
| Z435 | CN over Stoney Creek, Camrose 2 | 52.98640, -112.83920 | **BAD** | ok | **BAD** | n/a | ok | 2026-12-29 | The sim has a smooth hillside where the ravine is, 1.5 to 2.5 m above the track, so the bridge is buried. A bench is cut for the track in the next build. [photos](in-sim/review/Z435.jpg) |
| Z436 | CN over Stoney Creek, Camrose 3 | 52.97180, -112.84990 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast nearly white, large flat lime slopes. [photos](in-sim/review/Z436.jpg) |
| Z437 | CN over Stoney Creek, Camrose 4 | 52.96580, -112.85630 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast pinkish beige, large flat lime slopes. [photos](in-sim/review/Z437.jpg) |
| Z438 | CN over Stoney Creek, Camrose 5 | 52.95970, -112.85860 | ok | unclear | ok | ok | **BAD** | 2026-12-28 | The east end stops at the bank with no fill; ballast beige, lime slopes. [photos](in-sim/review/Z438.jpg) |
| Z439 | CN over Stoney Creek, Camrose 6 | 52.95600, -112.86420 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast beige, large flat lime slopes. [photos](in-sim/review/Z439.jpg) |
| Z440 | CPKC bridge at Gwynne, west | 52.98657, -113.21861 | ok | **BAD** | ok | ok | **BAD** | 2026-12-28 | Sits about 4 m south of the sim's track. Ties orange. [photos](in-sim/review/Z440.jpg) |
| Z441 | CPKC bridge at Gwynne, east | 52.98564, -113.20876 | ok | **BAD** | ok | ok | **BAD** | 2026-12-28 | Sits about 5 m south of the sim's track. Ties orange. [photos](in-sim/review/Z441.jpg) |
| Z442 | Highway 13 over CPKC, Bittern Lake | 53.00583, -113.06786 | ok | ok | **BAD** | n/a | ok | 2026-12-29 | The mound is a boulder that the sim puts on the deck, not ground. Boulders are now kept off every deck; look again after the next build. [photos](in-sim/review/Z442.jpg) |
| Z443 | CPKC over 63 Avenue | 53.49990, -113.49140 | **BAD** | ok | ok | ok | **BAD** | 2026-12-28 | The first two photos show no deck, only the sim's sagging track: it loads late. Ballast pinkish, ties orange. [photos](in-sim/review/Z443.jpg) |
| Z444 | CPKC over 13 Avenue | 53.44140, -113.48620 | ok | ok | ok | n/a | ok | 2026-12-29 | Seen again after the fix: track bed whole at both ends. |
| Z445 | CPKC over Blackmud Creek | 53.37960, -113.51920 | ok | ok | ok | n/a | ok | 2026-12-29 | Seen again after the fix: track bed whole at both ends. |
| Z446 | CPKC over Pipestone Creek, Millet | 53.07920, -113.46550 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange; the road bridge is greenish. [photos](in-sim/review/Z446.jpg) |
| Z447 | CPKC over Bigstone Creek | 53.03850, -113.43570 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, ballast pinkish, large flat lime slopes. [photos](in-sim/review/Z447.jpg) |
| Z448 | Highway 13 over CPKC, Wetaskiwin | 52.98891, -113.38149 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark road. [photos](in-sim/review/Z448.jpg) |
| Z449 | CPKC over Whitemud Creek | 53.25770, -113.64980 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z449.jpg) |
| Z450 | CPKC bridge east of Calmar | 53.25770, -113.66790 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z450.jpg) |
| Z451 | CPKC over Conjuring Creek | 53.25750, -113.82770 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, loose lime patches. [photos](in-sim/review/Z451.jpg) |
| Z452 | CPKC bridge west of Calmar | 53.25750, -113.83610 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z452.jpg) |
| Z454 | Former railway bridge at Sunnybrook Creek | 53.18277, -114.23964 | ok | ok | ok | ok | ok | 2026-12-29 | Taken again with the camera at the right height: on its trail, over the creek. |
| Z455 | Former railway bridge near Breton | 53.15545, -114.41033 | ok | **BAD** | ok | ok | ok | 2026-12-29 | Taken again with the camera at the right height: 12 m south of the old bridge in the photo. Moved in the next build. [photos](in-sim/review/Z455.jpg) |
| Z456 | CN over 127 Street | 53.58360, -113.54120 | **BAD** | ok | ok | ok | **BAD** | 2026-12-28 | The first two photos show no deck, only the sim's sagging track: it loads late. Ballast pinkish, ties orange. [photos](in-sim/review/Z456.jpg) |
| Z457 | CN over St. Albert Trail | 53.58360, -113.55890 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; ballast pinkish, ties orange. [photos](in-sim/review/Z457.jpg) |
| H458 | CN over Anthony Henday Drive | 53.56520, -113.66060 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; ties orange. [photos](in-sim/review/H458.jpg) |
| Z459 | Highway 770 over CN, Carvel | 53.52980, -114.21930 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark road. [photos](in-sim/review/Z459.jpg) |
| Z460 | CN over Mink Creek | 53.52646, -114.36260 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange; the sim's track is reddish. [photos](in-sim/review/Z460.jpg) |
| Z461 | CN bridge at Wabamun, east | 53.55330, -114.45120 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes, ballast pinkish, ties orange. Rails stop 25 m past the bridge although our ballast carries on. [photos](in-sim/review/Z461.jpg) |
| Z462 | CN bridge at Wabamun, west | 53.55520, -114.45390 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes, ballast pinkish, ties orange. Rails stop before our ballast does. [photos](in-sim/review/Z462.jpg) |
| Z463 | CN at 51 Avenue, Wabamun | 53.55670, -114.48480 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes, ballast pinkish, ties orange. Rails stop before our ballast does. [photos](in-sim/review/Z463.jpg) |
| Z464 | CN Sundance Spur bridge | 53.49481, -114.53259 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange. [photos](in-sim/review/Z464.jpg) |
| Z465 | Highway 759 over CN, Seba Beach | 53.57770, -114.73860 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Dark approaches and large flat lime slopes in a dry, straw-colored field. [photos](in-sim/review/Z465.jpg) |
| Z466 | CN over the Sturgeon River, Villeneuve | 53.65760, -113.76180 | unclear | ok | ok | ok | **BAD** | 2026-12-28 | The first photo shows no bridge (probably taken before it loaded). Ties orange, lime slopes. [photos](in-sim/review/Z466.jpg) |
| Z467 | CN bridge in St. Albert | 53.61280, -113.64220 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Loose lime patches. [photos](in-sim/review/Z467.jpg) |
| Z468 | Baseline Road over CPKC | 53.54120, -113.37340 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large loose lime slopes, ragged road ends. [photos](in-sim/review/Z468.jpg) |
| Z469 | CN over a local road, Sturgeon Valley | 53.67060, -113.57070 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange; small lime patches. [photos](in-sim/review/Z469.jpg) |
| Z470 | CN trestle west of Crozier Avenue | 53.68420, -113.54090 | ok | ok | ok | n/a | ok | 2026-12-29 | Seen again after the fix: track bed whole; ties in the new timber colour. |
| Z471 | CN over Crozier Avenue | 53.68700, -113.53300 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime slopes, ties orange, ballast beige. [photos](in-sim/review/Z471.jpg) |
| Z472 | CN over the Sturgeon River, Trestle Ridge | 53.70140, -113.53670 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes, ties orange. [photos](in-sim/review/Z472.jpg) |
| Z473 | CPKC over Pointe-aux-Pins Creek | 53.61630, -113.23020 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z473.jpg) |
| Z474 | CPKC over Ross Creek | 53.67680, -113.13130 | ok | ok | ok | n/a | ok | 2026-12-29 | Seen again after the fix: track bed whole at both ends. |
| Z475 | CN industrial spur bridge, Fort Saskatchewan | 53.71640, -113.18910 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | The sim's boulders stand on the deck; ties orange, lime slopes. Needs an exclusion for the boulders. [photos](in-sim/review/Z475.jpg) |
| Z476 | CN over the Sturgeon River, Gibbons | 53.85100, -113.30140 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; large flat lime slopes at both ends. [photos](in-sim/review/Z476.jpg) |
| Z477 | CN over Township Road 564 | 53.86180, -113.30480 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | Ties orange, ballast pinkish. [photos](in-sim/review/Z477.jpg) |
| Z478 | CN over the Redwater River, south | 53.97750, -113.12230 | ok | ok | unclear | **BAD** | **BAD** | 2026-12-28 | Our ballast lies across the road at the east end (a level crossing there): check it. [photos](in-sim/review/Z478.jpg) |
| Z479 | CN over the Redwater River, north | 53.98020, -113.12290 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, ballast pinkish, lime slopes; about 1.5 m off the sim's track. [photos](in-sim/review/Z479.jpg) |
| Z480 | CN Athabasca Spur bridge | 53.87390, -113.63840 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, ballast nearly white, lime slopes; the sim's track is brown. [photos](in-sim/review/Z480.jpg) |
| Z481 | CN bridge near Bruderheim, east | 53.76830, -112.81400 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange. [photos](in-sim/review/Z481.jpg) |
| Z482 | CN bridge near Bruderheim, west | 53.77110, -112.82140 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z482.jpg) |
| T130 | Capital Line and CN over 118 Avenue | 53.57050, -113.45850 | ok | ok | ok | ok |  | 2026-12-28 |  |
| M352 | CN over Highway 15 | 53.71060, -113.24250 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/M352.jpg) |
| Q353 | CN over Highway 37 | 53.71480, -113.55810 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes; steel and deck bright. [photos](in-sim/review/Q353.jpg) |
| D354 | CN over Highway 28A | 53.83770, -113.32220 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, ballast pinkish, lime slopes. [photos](in-sim/review/D354.jpg) |
| Z367 | CN over Victoria Trail | 53.57600, -113.38290 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. (Dark road patches at the south belong to the Yellowhead bridge next door.) [photos](in-sim/review/Z367.jpg) |
| Z371 | CN over Fort Road | 53.58350, -113.44690 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Girders bright red-brown, ties orange. [photos](in-sim/review/Z371.jpg) |
| Z374 | CN over 82 Street | 53.58360, -113.46730 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, ballast pinkish. [photos](in-sim/review/Z374.jpg) |
| Z377 | CN over 137 Avenue | 53.59940, -113.56540 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast pinkish, ties orange, girders bright red-brown. [photos](in-sim/review/Z377.jpg) |
| Q360 | Footbridge over St. Albert Trail | 53.64250, -113.62560 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z363 | Children's Bridge | 53.63220, -113.63170 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Deck and mast almost pure white. [photos](in-sim/review/Z363.jpg) |
| Z364 | Berrymore footbridge | 53.64160, -113.61990 | ok | ok | ok | ok | ok | 2026-12-28 | A little bright. |
| Z365 | Braeside Ravine footbridge | 53.64200, -113.60920 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Deck almost pure white in dark woods. [photos](in-sim/review/Z365.jpg) |
| Z366 | Otter Crescent footbridge | 53.65180, -113.60430 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Deck almost pure white. [photos](in-sim/review/Z366.jpg) |
| R291 | Highway 11, Rocky Mountain House | 52.41000, -114.95420 | unclear | ok | ok | ok | **BAD** | 2026-12-28 | The first photo shows no bridge (taken before it loaded; the ground is still blurry). Dark deck. [photos](in-sim/review/R291.jpg) |
| R293 | Highway 11A, Rocky Mountain House | 52.37640, -114.93990 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, small lime fins. [photos](in-sim/review/R293.jpg) |
| R324 | Highway 831, south of Waskatenau | 54.05880, -112.78020 | unclear | ok | ok | ok | **BAD** | 2026-12-28 | The first two photos show no bridge (taken before it loaded). Large flat lime slopes, dark road. [photos](in-sim/review/R324.jpg) |
| R329 | Highway 41, south of Elk Point | 53.86150, -110.89800 | unclear | ok | ok | ok | **BAD** | 2026-12-28 | The first photo shows no bridge (taken before it loaded). Large flat lime slopes, dark road. The sim's boulders lie on the road at both ends. [photos](in-sim/review/R329.jpg) |
| D356 | Highway 643 / Sturgeon River | 53.83290, -113.28300 | unclear | ok | ok | ok | **BAD** | 2026-12-28 | The first photo shows no bridge (taken before it loaded). Large flat lime slopes, dark road. [photos](in-sim/review/D356.jpg) |
| R330 | Highway 893, south of Heinsburg | 53.77140, -110.53330 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; lime slopes at the west end, dark road. [photos](in-sim/review/R330.jpg) |
| R332 | Highway 17, south of Onion Lake | 53.60370, -110.01100 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; large flat lime slopes, dark road. [photos](in-sim/review/R332.jpg) |
| R331 | R331 | 53.66030, -110.33680 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; lime slope at the west end, dark road. [photos](in-sim/review/R331.jpg) |
| Z372 | CN over the Capital Line | 53.58490, -113.43800 | unclear | ok | ok | ok | **BAD** | 2026-12-28 | Only the last photo shows the bridge; the first five show the sim's sagging track: it loads late. Ties orange, lime slopes. [photos](in-sim/review/Z372.jpg) |
| Z373 | CN over 66 Street | 53.58350, -113.44290 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, girders bright red-brown, lime slopes. [photos](in-sim/review/Z373.jpg) |
| K190 | Capital Line track north of Clareview | 53.60196, -113.41101 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Clareview Station roof is pure white and overexposed. [photos](in-sim/review/K190.jpg) |
| K191 | Capital Line track Belvedere - Clareview | 53.59511, -113.42216 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Belvedere roof pale lime-cream, Clareview roof pure white. Track color is good. [photos](in-sim/review/K191.jpg) |
| K192 | Capital Line track Coliseum - Belvedere | 53.57462, -113.45397 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Coliseum Station roof is a glowing turquoise, by far the brightest thing in view: mute it and weather it. Orange ties on the bridge beside grey-brown track. [photos](in-sim/review/K192.jpg) |
| K193 | Capital Line track Coliseum - Stadium | 53.56508, -113.46489 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Coliseum roof as K192. Stadium Station is a good match. [photos](in-sim/review/K193.jpg) |
| K194 | Capital Line track Stadium - 95 Street | 53.55506, -113.47634 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Tunnel portal and crossing slab almost white; station good. [photos](in-sim/review/K194.jpg) |
| K195 | Capital Line track at Health Sciences | 53.52041, -113.52581 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roof almost white. The sim's own photogrammetry of the station walls stands beside it, a bit ragged. [photos](in-sim/review/K195.jpg) |
| K196 | Capital Line track McKernan - Health Sciences | 53.51657, -113.52611 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roofs almost white. [photos](in-sim/review/K196.jpg) |
| K197 | Capital Line track South Campus - McKernan | 53.51059, -113.52610 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roof almost white. [photos](in-sim/review/K197.jpg) |
| K198 | Capital Line track Southgate - South Campus | 53.49805, -113.52623 | ok | ok | ok | ok | ok | 2026-12-28 | Good match. |
| K199 | Capital Line track Whitemud - Southgate | 53.48444, -113.51687 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roof almost white; orange ties on the Whitemud bridge beside grey-brown track. [photos](in-sim/review/K199.jpg) |
| K200 | Capital Line track Century Park - Whitemud | 53.46989, -113.51636 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roof almost white; orange ties on the Whitemud bridge. [photos](in-sim/review/K200.jpg) |
| K201 | Capital Line track south of Century Park | 53.44811, -113.51666 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roof almost white. [photos](in-sim/review/K201.jpg) |
| K202 | Capital Line track Blackmud Creek - Twin Brooks | 53.44264, -113.51818 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roof pure white. [photos](in-sim/review/K202.jpg) |
| K203 | Capital Line track Twin Brooks - Anthony Henday Drive | 53.43801, -113.51902 | ok | ok | ok | ok | ok | 2026-12-28 | Good match. |
| K204 | Capital Line track Anthony Henday Drive - Heritage Valley North | 53.43217, -113.54166 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Garage roof pure white, yard ground a bright cream. The photo from above is in cloud. [photos](in-sim/review/K204.jpg) |
| K205 | Valley Line track 102 Street - Churchill | 53.54327, -113.49258 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Track slab and platforms almost white. [photos](in-sim/review/K205.jpg) |
| K206 | Valley Line track Churchill - Quarters | 53.54391, -113.48662 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Track slab and platforms almost white. [photos](in-sim/review/K206.jpg) |
| K207 | Valley Line track Quarters - 96 Street | 53.54456, -113.48288 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Track slab and platforms almost white. [photos](in-sim/review/K207.jpg) |
| K210 | Valley Line track Strathearn - Holyrood | 53.53137, -113.45735 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K211 | Valley Line track Holyrood - Bonnie Doon | 53.52367, -113.45569 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roofs a little too white. [photos](in-sim/review/K211.jpg) |
| K212 | Valley Line track Bonnie Doon - Avonmore | 53.51440, -113.45510 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Slab and platforms a little too white. [photos](in-sim/review/K212.jpg) |
| K213 | Valley Line track Avonmore - Davies | 53.50716, -113.45504 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K214 | Valley Line track Davies - Whitemud | 53.49061, -113.44244 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Orange ties and dark deck at the Whitemud bridge, almost white slab beside it. [photos](in-sim/review/K214.jpg) |
| K215 | Valley Line track Whitemud - Millbourne | 53.47966, -113.44234 | ok | ok | ok | ok | **BAD** | 2026-12-28 | As K214 at the Whitemud bridge. [photos](in-sim/review/K215.jpg) |
| K216 | Valley Line track Millbourne - Grey Nuns | 53.46884, -113.43732 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K217 | Valley Line track Grey Nuns - Mill Woods | 53.45944, -113.43403 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K218 | Valley Line track south of Mill Woods | 53.45845, -113.42964 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Platform roof and slab almost white. [photos](in-sim/review/K218.jpg) |
| K219 | Metro Line track MacEwan - Kingsway | 53.55303, -113.50057 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole at the MacEwan curve. [photos](in-sim/review/K219.jpg) |
| K220 | Metro Line track Kingsway - NAIT, to the CYXD boundary | 53.56250, -113.50323 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K223 | Valley Line West track Lewis Farms - Anthony Henday Drive | 53.52271, -113.66530 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole. [photos](in-sim/review/K223.jpg) |
| K224 | Valley Line West track Anthony Henday Drive - Aldergrove | 53.52113, -113.65224 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Ground covers parts of the slab at Aldergrove; edges wavy. [photos](in-sim/review/K224.jpg) |
| K225 | Valley Line West track Aldergrove - 87 Avenue guideway | 53.52138, -113.64199 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole. [photos](in-sim/review/K225.jpg) |
| K226 | Valley Line West track 87 Avenue guideway - Meadowlark | 53.51946, -113.59814 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K227 | Valley Line West track Meadowlark - Glenwood | 53.52616, -113.59032 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K228 | Valley Line West track Glenwood - Jasper Place | 53.53568, -113.59030 | ok | ok | ok | ok | ok | 2026-12-28 | A little bright. |
| K229 | Valley Line West track Jasper Place - 149 Street | 53.54128, -113.58655 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K230 | Valley Line West track 149 Street - 142 Street | 53.54193, -113.57250 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Holes in the slab at 142 Street; slab almost white beside brown pavement. [photos](in-sim/review/K230.jpg) |
| K231 | Valley Line West track 142 Street - Glenora | 53.54449, -113.55726 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole at Glenora and 142 Street. [photos](in-sim/review/K231.jpg) |
| K232 | Valley Line West track Glenora - Groat Road | 53.54715, -113.54830 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Large holes in the slab between Glenora and Groat Road; orange ties on the bridge. [photos](in-sim/review/K232.jpg) |
| K233 | Valley Line West track Groat Road - 124 Street | 53.54752, -113.54109 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab at 124 Street; orange ties on the Groat Road bridge. [photos](in-sim/review/K233.jpg) |
| K234 | Valley Line West track 124 Street - 120 Street | 53.54641, -113.53229 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab at both stations. [photos](in-sim/review/K234.jpg) |
| K235 | Valley Line West track 120 Street - 116 Street | 53.54620, -113.52403 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole. |
| K236 | Valley Line West track 116 Street - 112 Street | 53.54620, -113.51713 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab along the whole stretch. [photos](in-sim/review/K236.jpg) |
| K237 | Valley Line West track 112 Street - NorQuest | 53.54621, -113.50868 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab missing over long stretches; jagged pieces at the corner. [photos](in-sim/review/K237.jpg) |
| K238 | Valley Line West track NorQuest - Alex Decoteau | 53.54337, -113.50486 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab missing between the platforms at NorQuest. [photos](in-sim/review/K238.jpg) |
| K239 | Valley Line West track Alex Decoteau - 102 Street | 53.54305, -113.49866 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole. |
| P137 | Clareview station | 53.60173, -113.41137 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof pure white and overexposed; the real one is weathered. [photos](in-sim/review/P137.jpg) |
| P138 | Belvedere station | 53.58829, -113.43287 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof pale lime-cream and walls peach: both too bright. [photos](in-sim/review/P138.jpg) |
| P139 | Coliseum station | 53.57058, -113.45858 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof a glowing turquoise like plastic: mute and weather it. Bridge deck beside it is plain beige with orange ties. [photos](in-sim/review/P139.jpg) |
| P140 | Stadium station | 53.55997, -113.47081 | ok | ok | ok | ok | ok | 2026-12-28 | The best station match: greys and dark steel. |
| P141 | Health Sciences/Jubilee stop | 53.52007, -113.52581 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and platform almost white. The sim's ragged photogrammetry stands beside it. [photos](in-sim/review/P141.jpg) |
| P142 | McKernan/Belgravia stop | 53.51306, -113.52611 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and platform almost white. [photos](in-sim/review/P142.jpg) |
| P143 | South Campus/Fort Edmonton Park stop | 53.50268, -113.52837 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and platform almost white. [photos](in-sim/review/P143.jpg) |
| P144 | Southgate stop | 53.48573, -113.51689 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and platform almost white. [photos](in-sim/review/P144.jpg) |
| P145 | Century Park stop | 53.45744, -113.51627 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and platform almost white. [photos](in-sim/review/P145.jpg) |
| P146 | Kingsway/Royal Alex stop | 53.55767, -113.50107 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and platform almost white. [photos](in-sim/review/P146.jpg) |
| P149 | 102 Street stop | 53.54316, -113.49466 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Slab whole now. Two spikes of the sim's photogrammetry still stand in the stop. [photos](in-sim/review/P149.jpg) |
| P150 | Churchill stop | 53.54345, -113.48982 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | The street shows through between the platforms. [photos](in-sim/review/P150.jpg) |
| P151 | Quarters stop | 53.54446, -113.48345 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole. |
| P153 | Strathearn stop | 53.53174, -113.46299 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Slab and roofs a little too white. [photos](in-sim/review/P153.jpg) |
| P154 | Holyrood stop | 53.52717, -113.45739 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| P155 | Bonnie Doon stop | 53.51941, -113.45540 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: the slab is whole. |
| P156 | Avonmore stop | 53.51003, -113.45508 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| P158 | Millbourne/Woodvale stop | 53.47503, -113.43900 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Small holes in the slab. [photos](in-sim/review/P158.jpg) |
| P159 | Grey Nuns stop | 53.46275, -113.43462 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: the slab is whole. |
| P160 | Mill Woods stop | 53.45838, -113.43020 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and platform almost white. [photos](in-sim/review/P160.jpg) |
| P161 | Lewis Farms stop | 53.52276, -113.66698 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: the slab is whole and above the ground. |
| P162 | Aldergrove/Belmead stop | 53.52123, -113.64826 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab half under the ground, wavy edges; the south platform is cut into too. [photos](in-sim/review/P162.jpg) |
| P165 | Meadowlark stop | 53.52185, -113.59489 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| P166 | Glenwood/Sherwood stop | 53.53095, -113.59030 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole. |
| P167 | Jasper Place stop | 53.53982, -113.59033 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | South half of the slab is under the ground. [photos](in-sim/review/P167.jpg) |
| P168 | Stony Plain Road/149 Street stop | 53.54132, -113.58053 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Small holes in the slab at the west end. [photos](in-sim/review/P168.jpg) |
| P169 | Grovenor/142 Street stop | 53.54315, -113.56459 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Hole in the slab at the west end, jagged pieces east of the stop; roofs and slab almost white. [photos](in-sim/review/P169.jpg) |
| P170 | Glenora stop | 53.54650, -113.55033 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole. |
| P171 | 124 Street stop | 53.54698, -113.53681 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab at both ends; roofs almost white. [photos](in-sim/review/P171.jpg) |
| P172 | Brewery/120 Street stop | 53.54619, -113.52771 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged slab ends; roofs and slab almost white. [photos](in-sim/review/P172.jpg) |
| P173 | The Yards/116 Street stop | 53.54620, -113.52035 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | East half of the slab is under the ground; jagged edges. [photos](in-sim/review/P173.jpg) |
| P174 | MacEwan Arts/112 Street stop | 53.54621, -113.51479 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab. [photos](in-sim/review/P174.jpg) |
| P175 | NorQuest stop | 53.54525, -113.50486 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab missing between the platforms, loose triangles at both ends. [photos](in-sim/review/P175.jpg) |
| P176 | Alex Decoteau stop | 53.54305, -113.50199 | ok | ok | ok | ok | ok | 2026-12-29 | Fixed: slab whole. |
| P177 | Twin Brooks station | 53.44031, -113.51849 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof almost white; the grey platform is a good match. [photos](in-sim/review/P177.jpg) |
| P178 | Heritage Valley North station | 53.42597, -113.54550 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roofs pure white and overexposed. [photos](in-sim/review/P178.jpg) |
| U397 | Quarters portal and Chinatown gate | 53.54490, -113.48095 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and slab almost white; the gate is a bright orange-yellow. [photos](in-sim/review/U397.jpg) |
| U398 | Tawatina portal | 53.54178, -113.47717 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Tall plain walls almost white, bright lime cap; stands well above the trees around it. [photos](in-sim/review/U398.jpg) |
| U399 | 95 Street portal | 53.55009, -113.48209 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Tunnel roof almost white. [photos](in-sim/review/U399.jpg) |
| U400 | Menzies north portal | 53.53271, -113.51068 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime block on top of the portal; it does not join the hillside behind it. [photos](in-sim/review/U400.jpg) |
| U401 | Menzies south portal | 53.52736, -113.51563 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime cap on the portal. [photos](in-sim/review/U401.jpg) |
| U402 | University south portal | 53.52124, -113.52581 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| U403 | Metro Line portal and MacEwan station | 53.54771, -113.49896 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Station roof almost white; plain beige track bed. [photos](in-sim/review/U403.jpg) |
| U404 | Yellowhead underpass | 53.58276, -113.44200 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| U405 | 111 Street underpass | 53.49522, -113.51676 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Walls and struts bright cream. [photos](in-sim/review/U405.jpg) |
| U406 | Belgravia underpass | 53.50680, -113.52742 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Portal walls bright cream. [photos](in-sim/review/U406.jpg) |
| U407 | 23 Avenue underpass | 53.45138, -113.51667 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| B255 | Fairmont Hotel Macdonald | 53.54030, -113.48950 | ok | ok | ok | ok | ok | 2026-12-28 | The sim's own photogrammetry; nothing of ours to match. |
| B266B | Houses, 85 Street west side, 92 to 95 Avenue | 53.52909, -113.45801 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| B266C | Houses, 85 Street east side, 95 to 98 Avenue | 53.53457, -113.45607 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| B266D | Houses, 84 Street east side, 98 to 101 Avenue | 53.53872, -113.45581 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| B266E | Houses, 84 Street east side, 101 to 104 Avenue | 53.54396, -113.45676 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| B266F | Houses, 84 Street east side, 104 to 106 Avenue | 53.54776, -113.45678 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| B508 | École Michaëlle-Jean | 53.54025, -113.45577 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z483 | Highway 43 over CN, Onoway | 53.70270, -114.22220 | ok | **BAD** | **BAD** | ok | ok | 2026-12-29 | Both decks sat 2 to 3 m to one side of the road (moved), and the approach ends stand a little above the ground. [photos](in-sim/review/Z483.jpg) |
| Z484 | CN bridge east of Onoway, west | 53.70870, -114.04290 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z485 | CN over Kilini Creek | 53.69940, -114.12330 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z486 | CN over the Sturgeon River, Gunn | 53.71710, -114.28340 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z487 | CN bridge east of Onoway, east | 53.70810, -113.97190 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z488 | CN bridge west of Onoway | 53.70400, -114.24210 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z489 | CN bridge beside Highway 43, Cherhill | 53.82490, -114.71100 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z490 | CN over the Pembina River, Sangudo | 53.88820, -114.91590 | ok | **BAD** | ok | n/a | ok | 2026-12-29 | The east approach veered off the track by about 4 m (moved). [photos](in-sim/review/Z490.jpg) |
| Z491 | CN trestle west of Sangudo 1 | 53.88740, -114.92770 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z492 | CN trestle west of Sangudo 2 | 53.88800, -114.93550 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z493 | CN bridge west of Sangudo 3 | 53.88760, -114.94860 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z494 | CN bridge west of Sangudo 4 | 53.88630, -114.96410 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z495 | CN bridge west of Sangudo 5 | 53.88790, -114.97310 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z496 | Rochfort Bridge | 53.90390, -115.02050 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z497 | CN trestle east of Mayerthorpe | 53.93750, -115.07770 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z498 | CN over Range Road 83, Mayerthorpe | 53.94760, -115.11750 | ok | ok | ok | ok | ok | 2026-12-29 | The photo shows no track here. |
| Z499 | CN over the Little Paddle River, Mayerthorpe | 53.95980, -115.15080 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z500 | CN bridge northwest of Mayerthorpe | 54.02130, -115.24770 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z501 | CN trestle over Highway 16, Magnolia | 53.59200, -114.85850 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z502 | CN bridge east of Entwistle | 53.59960, -114.95610 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z503 | CN over the Pembina River, Entwistle | 53.59290, -115.00220 | ok | **BAD** | ok | n/a | ok | 2026-12-29 | The deck sat about 2 m to one side of the track (moved). [photos](in-sim/review/Z503.jpg) |
| Z504 | CN bridge at Lakeshore Road | 53.57300, -114.61930 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z505 | CN bridge west of Wildwood | 53.60550, -115.27030 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z506 | Highway 16A over CN, Entwistle | 53.59130, -114.99010 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Both approach ends stand above the ground, with a visible step. [photos](in-sim/review/Z506.jpg) |
| Z507 | Range Road 75A over CN, Evansburg | 53.59490, -115.02140 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Both approach ends stand above the ground, with a visible step. [photos](in-sim/review/Z507.jpg) |
| Z509 | Highway 18 over Wabash Creek | 54.15222, -113.94553 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z510 | Township Road 600 over Namepi Creek | 54.15155, -113.02909 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z511 | Highway 18 over Tributary To Redwater River | 54.14454, -113.52971 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z512 | Lac La Biche Subdivision over Kennedy Creek | 54.12698, -113.12337 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z513 | Range Road 272 over Wabash Creek | 54.10225, -113.95090 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z513.jpg) |
| Z514 | Township Road 592 over Redwater River | 54.09376, -113.56690 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z514.jpg) |
| Z515 | Township Road 592 over Redwater River | 54.09423, -113.47505 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z515.jpg) |
| Z516 | Range Road 235 over Redwater River | 54.07698, -113.42504 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z517 | Range Road 234A over Redwater River | 54.07683, -113.40647 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z518 | Range Road 233 over Redwater River | 54.07575, -113.37492 | ok | **BAD** | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved, and 2 m off it. Changed in the next build. [photos](in-sim/review/Z518.jpg) |
| Z519 | Range Road 205 over Namepi Creek | 54.07774, -112.97568 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z520 | Township Road 590 over Redwater River | 54.06507, -113.57931 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z520.jpg) |
| Z521 | Range Road 245 over Redwater River | 54.07108, -113.57555 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z521.jpg) |
| Z522 | Range Road 232 over Redwater River | 54.07353, -113.35005 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z522.jpg) |
| Z523 | Township Road 590 over Redwater River | 54.06510, -113.32245 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z524 | Range Road 12 over Wabash Creek | 54.05941, -114.05154 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z524.jpg) |
| Z525 | Range Road 251 over Redwater River | 54.05683, -113.59527 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z526 | Highway 28 over Namepi Creek | 54.06133, -112.95936 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z527 | Railway bridge over Namepi Creek | 54.05537, -112.95707 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z528 | Victoria Trail over Waskatenau Creek | 54.06232, -112.77332 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z529 | Range Road 252 over Redwater River | 54.05083, -113.61966 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z530 | Range Road 231 over Redwater River | 54.05089, -113.29782 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z530.jpg) |
| Z531 | Railway bridge | 54.05442, -112.96044 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z532 | Range Road 253 over Redwater River | 54.04134, -113.64478 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z532.jpg) |
| Z533 | Range Road 230 over Redwater River | 54.04143, -113.27310 | ok | ok | ok | ok | **BAD** | 2026-12-29 | Gravel road, drawn as paved. Changed in the next build. [photos](in-sim/review/Z533.jpg) |
| Z534 | Township Road 584 over Redwater River | 54.03624, -113.26283 | ok | ok | ok | ok | ok | 2026-12-29 | Seen again after the fix: gravel, and on its road. |
| Z535 | Range Road 225 over Redwater River | 54.03141, -113.24828 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z536 | Range Road 224 over Redwater River | 54.02286, -113.22365 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z537 | Range Road 223 over Redwater River | 54.01288, -113.19879 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z538 | Range Road 222 over Redwater River | 54.00236, -113.17403 | ok | ok | ok | ok | ok | 2026-12-29 | The sim scatters boulders over the gravel road just past our approach. |
| Z539 | Highway 28 over Redwater River | 53.98805, -113.14924 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z540 | Highway 651 over MacDonald Creek | 53.97777, -114.32449 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z541 | Township Road 580 over Redwater River | 53.97798, -113.11866 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z542 | Range Road 215 over Redwater River | 53.96875, -113.09978 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z543 | Range Road 214 over Redwater River | 53.95939, -113.07500 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z544 | Range Road 212 over Redwater River | 53.92440, -113.02544 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z545 | Range Road 210C over Redwater River | 53.89674, -112.99564 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z546 | Township Road 570 over Riviere Qui Barre | 53.89043, -113.98121 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z547 | Highway 38 over Beaverhill Creek | 53.88915, -112.94999 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z548 | Range Road 231A over Sturgeon River | 53.84880, -113.29863 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z549 | Range Road 205 over Astotin Creek | 53.84554, -112.95093 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z550 | Range Road 204 over Beaverhill Creek | 53.84790, -112.92621 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z551 | 50 Avenue over Sturgeon River | 53.82990, -113.33484 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z552 | Range Road 203 over Beaverhill Creek | 53.83278, -112.90151 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z553 | Local road over Sturgeon River | 53.81795, -113.36764 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z554 | Range Road 201 over Beaverhill Creek | 53.81894, -112.85188 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z555 | Range Road 200 over Beaverhill Creek | 53.81540, -112.82724 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z556 | Range Road 195 over Beaverhill Creek | 53.81083, -112.80245 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z557 | Range Road 194 over Beaverhill Creek | 53.80508, -112.77759 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z558 | Secondary Road 642 over Riviere Qui Barre | 53.80337, -113.92324 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z559 | Township Road 560 over Beaverhill Creek | 53.80279, -112.75647 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z560 | Range Road 193 over Beaverhill Creek | 53.80116, -112.75205 | ok | ok | **BAD** | n/a | ok | 2026-12-29 | A boulder of the sim's stands on the west approach. Boulders are kept off in the next build. [photos](in-sim/review/Z560.jpg) |
| Z561 | Sunnyside Road over Sturgeon River | 53.78140, -113.42158 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z562 | Range Road 241 | 53.76380, -113.44874 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z563 | Township Road 553 over Astotin Creek | 53.76030, -113.06652 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z564 | Township Road 552 over Rivière Qui Barre | 53.74519, -113.87083 | ok | ok | ok | ok | ok | 2026-12-29 | The road may be gravel; the photo does not settle it. |
| Z565 | Township Road 552 over Sturgeon River | 53.74544, -113.46554 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z566 | Township Road 552 over Beaverhill Creek | 53.74522, -112.68207 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z567 | Range Road 25 over Sturgeon River | 53.74369, -114.27434 | ok | **BAD** | ok | ok | ok | 2026-12-29 | 6 m south of its road. Moved in the next build. [photos](in-sim/review/Z567.jpg) |
| Z568 | Nikoodi Road over Sturgeon River | 53.72938, -114.47981 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z569 | Range Road 25 over Sturgeon River | 53.73415, -114.27431 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z570 | Range Road 21 over Sturgeon River | 53.72617, -114.17540 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z571 | Highway 37 over Toad Creek | 53.73154, -114.10468 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z572 | Highway 37 over Sturgeon River | 53.72710, -114.04130 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z573 | Range Road 274 over Sturgeon River | 53.72509, -113.96730 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z574 | Local road over Sturgeon River | 53.73249, -113.52078 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z575 | Range Road 243 over Sturgeon River | 53.73149, -113.49606 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z576 | Range Road 190 over Beaverhill Creek | 53.72902, -112.67826 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z577 | Highway 43 over Sturgeon River | 53.71745, -114.28262 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z578 | Township Road 550 over Sturgeon River | 53.71681, -114.14853 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z579 | Range Road 15 over Sturgeon River | 53.71853, -114.12581 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z580 | Township Road 550A over Sturgeon River | 53.71871, -114.10455 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z581 | Range Road 10 over Sturgeon River | 53.72458, -114.00186 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z582 | Range Road 273 over Sturgeon River | 53.71954, -113.94186 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z583 | Highway 37 over Sturgeon River | 53.71564, -113.93172 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z584 | Highway 37 over Rivière Qui Barre | 53.71627, -113.85251 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z585 | Range Road 31A over Sturgeon River | 53.71370, -114.33059 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z586 | Range Road 271 over Sturgeon River | 53.71309, -113.86090 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z587 | Highway 44 over Sturgeon River | 53.71146, -113.81860 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z588 | Range Road 185 | 53.70798, -112.63157 | ok | ok | **BAD** | n/a | ok | 2026-12-29 | A boulder of the sim's stands on the approach. Boulders are kept off in the next build. [photos](in-sim/review/Z588.jpg) |
| Z589 | Footbridge over Highway 15 | 53.69930, -113.22170 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z590 | Township Road 544 over Sturgeon River | 53.68744, -113.79638 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z591 | Range Road 251 over Sturgeon River | 53.68582, -113.56850 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z592 | Township Road 544 over Ross Creek | 53.68679, -113.14257 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z593 | Local road over Sturgeon River | 53.68419, -114.59152 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z594 | Range Road 263 over Sturgeon River | 53.66742, -113.76460 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z595 | Villeneuve Road over Tributary To Sturgeon River | 53.65799, -113.69363 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z596 | Range Road 262 over Sturgeon River | 53.63893, -113.73815 | ok | ok | **BAD** | n/a | ok | 2026-12-29 | A row of the sim's boulders lies across the deck. Boulders are kept off in the next build. [photos](in-sim/review/Z596.jpg) |
| Z597 | Perron Street over Sturgeon River | 53.63552, -113.62712 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z598 | Range Road 181 over Beaverhill Creek | 53.63551, -112.53266 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z599 | Sangudo Subdivision over Sturgeon River | 53.63092, -113.63348 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z600 | Amisk Wâciw Âsokan (Beaver Hills Bridge) | 53.62846, -113.32239 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z601 | Township Road 540 over Beaverhill Creek | 53.62889, -112.52825 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z602 | Meadowview Drive over Sturgeon River | 53.61755, -113.71554 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z603 | Range Road 180 over Beaverhill Creek | 53.60945, -112.50841 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z604 | Highway 44 over Atim Creek | 53.59713, -113.81431 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z605 | Service road over road | 53.60063, -113.44659 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z606 | Township Road 534 over Beaverhill Creek | 53.59978, -112.50103 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z607 | Winterburn Road NW over Anthony Henday Drive NW | 53.58274, -113.68929 | ok | ok | ok | ok | ok | 2026-12-29 | The deck is as wide as the road and the path beside it. |
| Z608 | Range Road 40B over Yellowhead Highway | 53.57003, -114.46529 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z609 | Yellowhead Highway over Range Road 35 | 53.57007, -114.41943 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z610 | Ramp over Yellowhead Highway | 53.56918, -114.15777 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z611 | Footbridge over 118 Avenue NW | 53.57033, -113.50653 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z612 | Footbridge over Local Road | 53.57028, -113.45724 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z613 | 82 Street NW over Rat Creek | 53.56002, -113.46731 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z614 | Footbridge | 53.56266, -113.26541 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z615 | Footbridge | 53.56156, -113.26246 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z616 | Jasper Avenue NW | 53.55039, -113.47400 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z617 | Footbridge over Rowland Road NW | 53.54989, -113.45847 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z618 | Footbridge over Wayne Gretzky Drive NW | 53.54655, -113.44200 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z619 | 142 Street NW over Mackinnon Ravine | 53.53866, -113.56564 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z620 | Footbridge | 53.53853, -113.49513 | ok | unclear | ok | ok | ok | 2026-12-28 | Inside a photogrammetry tower. |
| Z621 | Footbridge over 98 Avenue NW | 53.53787, -113.47681 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z622 | Service road over railway | 53.53636, -113.37105 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z623 | 142 Street NW over MacKenzie Ravine | 53.52909, -113.56563 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z624 | Railway bridge over 109 Street NW | 53.53409, -113.50920 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z625 | Footbridge | 53.52761, -113.48625 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z626 | Service road | 53.52912, -113.00227 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z627 | Service road over 170 Street NW | 53.52164, -113.61559 | ok | unclear | ok | ok | ok | 2026-12-28 | Stands beside the sim's own photogrammetry ramp; look closer. |
| Z628 | Saskatchewan Drive NW over Fort Hill Road NW | 53.52319, -113.50473 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z629 | Footbridge over Belgravia Road NW | 53.50665, -113.53220 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z630 | Hillshire Boulevard | 53.50934, -113.27665 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z631 | 69 Avenue NW | 53.50246, -113.66515 | ok | unclear | ok | ok | ok | 2026-12-28 | East end crosses a parallel road; look closer. |
| Z632 | Footbridge over Wolf Willow Ravine | 53.50292, -113.60237 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z633 | Footbridge over Patricia Ravine | 53.50368, -113.59335 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z634 | Whitemud Drive NW over Local Road | 53.50364, -113.56678 | ok | ok | **BAD** | n/a | ok | 2026-12-29 | The ramp had a second deck inside the main one, with its railings across the lanes. Taken out in the next build. [photos](in-sim/review/Z634.jpg) |
| Z635 | Footbridge over Whitemud Creek | 53.50467, -113.56191 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z636 | Ramp | 53.50488, -113.53596 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z637 | Footbridge over creek | 53.48947, -113.60084 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z638 | Footbridge over Whitemud Drive NW | 53.48256, -113.56603 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z639 | Cameron Heights Drive NW | 53.47176, -113.63427 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z640 | Footbridge over Terwillegar Drive NW | 53.46158, -113.58716 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z641 | 23 Avenue NW over Whitemud Creek | 53.45537, -113.54843 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z642 | Footbridge over Whitemud Creek | 53.46165, -113.54832 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z643 | Local road over creek | 53.44674, -113.60578 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z644 | Footbridge over Blackmud Creek | 53.44610, -113.51498 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z645 | 23 Avenue NW | 53.45398, -113.35393 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z646 | Camrose Subdivision | 53.45102, -113.33861 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z647 | 66 Street NW over Anthony Henday Drive NW | 53.43564, -113.44149 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z648 | Footbridge | 53.42983, -113.61790 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z649 | Rabbit Hill Road NW over Anthony Henday Drive NW | 53.43063, -113.58284 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z650 | Ellerslie Road SW over Whitemud Creek | 53.42492, -113.56693 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z651 | Ellerslie Road SW | 53.42481, -113.49890 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z652 | 30 Avenue SW over Blackmud Creek | 53.40670, -113.51802 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z653 | 41 Avenue SW | 53.39575, -113.60731 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z654 | Range Road 245B over Blackmud Creek | 53.38723, -113.51737 | ok | **BAD** | ok | ok | ok | 2026-12-29 | 3.5 m south of its road. Moved in the next build. [photos](in-sim/review/Z654.jpg) |
| Z655 | Genesee Bridge over North Saskatchewan River | 53.37778, -114.28170 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z656 | 73 Avenue SW over Whitemud Creek | 53.36687, -113.60239 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z657 | Township Road 510 over Blackmud Creek | 53.36685, -113.51668 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z658 | Nisku Spine Road over Blackmud Creek | 53.35642, -113.51272 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z659 | 167 Street SW over Whitemud Creek | 53.35464, -113.61047 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z660 | Highway 626 over Amisk Creek | 53.35236, -112.55650 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z661 | Highway 770 over Local Road | 53.33607, -114.30412 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z662 | 105 Avenue SW over Whitemud Creek | 53.33801, -113.61989 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z663 | Highway 625 over Blackmud Creek | 53.33787, -113.49290 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z664 | Poundmaker Trail over Amisk Creek | 53.32105, -112.54316 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z665 | Township Road 502A over Strawberry Creek | 53.31103, -114.05249 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z666 | Township Road 502 over Whitemud Creek | 53.30881, -113.63728 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z667 | Range Road 281 over Weed Creek | 53.29974, -113.98006 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z668 | Range Road 265 over Tributary To Conjuring Creek | 53.30054, -113.78111 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z669 | Range Road 271 over Conjuring Creek | 53.28871, -113.82964 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's boulders stand on the approach. Boulders are kept off in the next build. [photos](in-sim/review/Z669.jpg) |
| Z670 | Range Road 185 over Amisk Creek | 53.28636, -112.61138 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z671 | Range Road 15 over Strawberry Creek | 53.28139, -114.12322 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z672 | Township Road 500 over Tributary To Weed Creek | 53.27960, -113.96712 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z673 | Township Road 500 over Conjuring Creek | 53.27964, -113.82189 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z674 | Township Road 500 over Tributary To Conjuring Creek | 53.27960, -113.74432 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z675 | 50 Street over Queen Elizabeth II Highway | 53.28406, -113.54975 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z676 | Range Road 20A over Strawberry Creek | 53.27280, -114.17074 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z677 | Highway 622 over Strawberry Creek | 53.27345, -114.15926 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z678 | Highway 39 over Whitemud Creek | 53.26513, -113.63923 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z679 | Range Road 184 over Amisk Creek | 53.27300, -112.58699 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z680 | Range Road 23 over Strawberry Creek | 53.26414, -114.21931 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z681 | Range Road 280 over Tributary To Weed Creek | 53.25890, -113.95172 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z682 | Township Road 494 over Tributary To Weed Creek | 53.25055, -113.94822 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z683 | Ramp over Queen Elizabeth II Highway | 53.25269, -113.56170 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z684 | Range Road 11 over Weed Creek | 53.24078, -114.02429 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z685 | Round Hill Subdivision | 53.24063, -112.52626 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z686 | Range Road 32 over Strawberry Creek | 53.22482, -114.34293 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z687 | Range Road 31 over Strawberry Creek | 53.22602, -114.31863 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z688 | 52 Street over Weed Creek | 53.23436, -114.05064 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z689 | Range Road 33A over Little Strawberry Creek | 53.22019, -114.36733 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z690 | Breton Subdivision over Weed Creek | 53.22463, -114.07015 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z691 | Township Road 492 over Weed Creek | 53.22148, -114.06859 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z692 | Township Road 490 over Weed Creek | 53.19236, -114.06761 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z693 | Township Road 484 over Little Strawberry Creek | 53.16327, -114.41148 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z694 | Township Road 482 over Highway 2 | 53.13420, -113.59738 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z695 | Range Road 10 over Weed Creek | 53.12483, -114.00188 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z696 | Highway 616 over Queen Elizabeth II Highway | 53.09047, -113.59887 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z697 | 45 Avenue over Eyot Creek | 53.09063, -113.47740 | ok | unclear | ok | ok | ok | 2026-12-28 | No road in the sim. |
| Z698 | Highway 2A over Pipestone Creek | 53.07917, -113.46588 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z699 | Range Road 243A over Pipestone Creek | 53.06942, -113.44926 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z700 | Local road over Tributary To Pigeon Lake | 53.05453, -114.17782 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z701 | Range Road 263 over Pipestone Creek | 53.05377, -113.73219 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z702 | Range Road 242 over Pipestone Creek | 53.04907, -113.41512 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z703 | Township Road 472 over Pipestone Creek | 53.04709, -113.40948 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z704 | Highway 2A over Bigstone Creek | 53.03838, -113.43611 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z705 | Range Road 234 over Pipestone Creek | 53.03684, -113.32327 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z706 | Range Road 232 over Pipestone Creek | 53.02728, -113.27024 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z707 | Township Road 470 over Queen Elizabeth II Highway | 53.01778, -113.62900 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z708 | Township Road 470 over Bigstone Creek | 53.01798, -113.44388 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z709 | Range Road 252 over Bigstone Creek | 53.00163, -113.53545 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z710 | Range Road 251 over Bigstone Creek | 52.99889, -113.51135 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z711 | Range Road 250 over Bigstone Creek | 52.99618, -113.48705 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z712 | Range Road 245 over Bigstone Creek | 53.00152, -113.46275 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's boulders lie on both approaches. Boulders are kept off in the next build. [photos](in-sim/review/Z712.jpg) |
| Z713 | Range Road 231A over Pipestone Creek | 53.00168, -113.23054 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z714 | Township Road 464 over Maskwa Creek | 52.98893, -113.53958 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z715 | Range Road 231 over Weiller Creek | 52.98543, -113.22039 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z716 | Highway 13 over Pipestone Creek | 52.99404, -113.21358 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z717 | Highway 822 over Pipestone Creek | 52.97963, -113.19870 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z718 | Range Road 220 over Battle River | 52.96864, -113.07346 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z719 | Highway 13 over Queen Elizabeth II Highway | 52.95985, -113.64613 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z720 | Highway 613 over Weiller Creek | 52.95966, -113.27854 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z721 | Township Road 462 over Battle River | 52.95926, -113.17382 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z722 | Range Road 215A over Battle River | 52.95719, -113.03390 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z723 | Range Road 215A | 52.95983, -113.03273 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z724 | Highway 21 over Battle River | 52.94857, -112.96436 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z725 | Township Road 455 over Highway 2 | 52.91623, -113.64464 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z726 | Township Road 454 over Battle River | 52.90159, -113.20362 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z727 | Secondary Highway 611 over Queen Elizabeth II Highway | 52.84342, -113.64457 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z728 | Menaik Road over Queen Elizabeth II Highway | 52.78538, -113.64316 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z729 | Township Road 435 over Queen Elizabeth II Highway | 52.74168, -113.64448 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z730 | Queen Elizabeth II Highway over Highway 53 | 52.67617, -113.65140 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z731 | Queen Elizabeth II Highway over Battle River | 52.65800, -113.66107 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z732 | Matejka Road over Queen Elizabeth II Highway | 52.63848, -113.66372 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z733 | Queen Elizabeth II Highway over Wolf Creek | 52.62217, -113.66329 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z734 | Queen Elizabeth II Highway Northbound over Highway 604 | 52.57933, -113.66271 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z735 | Ramp over Queen Elizabeth II Highway | 52.55950, -113.66211 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z736 | C and E Trail over Queen Elizabeth II Highway | 52.51050, -113.68619 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z737 | Queen Elizabeth II Highway over Highway 12 | 52.46286, -113.78494 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z738 | Queen Elizabeth II Highway over Hoadley Subdivision | 52.44307, -113.80495 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z739 | Highway 597 over Queen Elizabeth II Highway | 52.37501, -113.82230 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z740 | Queen Elizabeth II Highway over Blindman River | 52.35762, -113.83512 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z741 | Queen Elizabeth II Highway over Brazeau Subdivision | 52.33770, -113.85130 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z742 | Township Road 390 over Queen Elizabeth II Highway | 52.31753, -113.86112 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z743 | Highway 11 over Queen Elizabeth II Highway | 52.28731, -113.86106 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground comes up through both decks in small patches near the ends. [photos](in-sim/review/Z743.jpg) |
| Z744 | Edgar Industrial Drive over Red Deer Subdivision | 52.28858, -113.85554 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground comes up through the middle deck and its approach in small patches. [photos](in-sim/review/Z744.jpg) |
| Z745 | Red Deer Subdivision over Red Deer River | 52.26794, -113.86392 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z746 | Queen Elizabeth II Highway over Red Deer River | 52.26850, -113.86313 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z747 | Township Road 382 | 52.25917, -113.85777 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z748 | Footbridge over Red Deer River | 52.26364, -113.85021 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z749 | 32 Street over Queen Elizabeth II Highway | 52.24889, -113.84143 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground comes up through the deck in three patches near the ends. [photos](in-sim/review/Z749.jpg) |
| Z750 | Footbridge | 52.25129, -113.84107 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z751 | Queen Elizabeth II Highway over Taylor Drive | 52.23243, -113.82290 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground comes up through one of the four decks, near both ends. [photos](in-sim/review/Z751.jpg) |
| Z752 | Ramp over Queen Elizabeth II Highway | 52.22768, -113.81580 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z753 | McKenzie Road over Queen Elizabeth II Highway | 52.20125, -113.81424 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground comes up through the deck in one patch near the east end. [photos](in-sim/review/Z753.jpg) |
| Z754 | Highway 42 over Queen Elizabeth II Highway | 52.14299, -113.81393 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z755 | Township Road 354 over Queen Elizabeth II Highway | 52.02645, -113.93127 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z756 | Highway 54 over Queen Elizabeth II Highway | 52.00224, -113.96133 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z758 | Highway 27 over Queen Elizabeth II Highway | 51.79455, -114.02482 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z759 | Highway 582 over Queen Elizabeth II Highway | 51.66394, -114.02614 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z760 | Highway 581 over Highway 2 | 51.56204, -114.02582 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z761 | Township Road 292 over Queen Elizabeth II Highway | 51.47474, -114.02514 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z762 | Township Road 285 over Queen Elizabeth II Highway | 51.43119, -114.00189 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z763 | Township Road 282 over Queen Elizabeth II Highway | 51.38733, -114.00187 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z764 | Veterans Boulevard NE over Queen Elizabeth II Highway | 51.29998, -114.00175 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z765 | Footbridge over Queen Elizabeth II Highway | 51.28303, -114.00148 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z766 | Ramp over Yankee Valley Boulevard SE | 51.27077, -114.00146 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z767 | 40 Avenue SW over Main Street S | 51.25639, -114.00514 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z768 | 40 Avenue SW over Queen Elizabeth II Highway | 51.25648, -114.00151 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z769 | Township Road 263 over Nose Creek | 51.22722, -113.99683 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z770 | Township Road 262 over Queen Elizabeth II Highway | 51.21258, -114.00146 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z771 | Township Road 262 over Nose Creek | 51.21251, -113.99666 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z772 | Ramp over Queen Elizabeth II Highway | 51.19767, -114.00151 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z773 | Railway bridge over Nose Creek | 51.18684, -114.00612 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z774 | Yellowhead Highway over the Pembina River, Entwistle | 53.59211, -115.00323 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z775 | Highway 16A over the Pembina River, Entwistle | 53.59972, -115.00390 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z776 | 40 Avenue SW over Red Deer Subdivision | 51.25634, -114.00827 | ok | ok | ok | ok | ok | 2026-12-29 | The sim's photo shows the east side still under construction. |
| Z777 | Highway 644 over Redwater River | 53.94901, -113.06258 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z778 | Highway 627 over the mine haul road | 53.45417, -114.48789 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z779 | Range Road 270 over Falun Creek | 52.99990, -113.77599 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z781 | Stoney Trail NE over Red Deer Subdivision | 51.17596, -114.02074 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z782 | Stoney Trail NE over Nose Creek | 51.17602, -114.01617 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z783 | Ramp over a ramp | 51.17815, -114.00294 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z784 | Ramp over Deerfoot Trail NE | 51.17578, -114.00107 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z785 | Ramp over Stoney Trail NE | 51.17589, -113.99572 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z786 | MÃ©tis Trail NE over Stoney Trail NE | 51.17570, -113.96949 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z787 | 14 Street NW over Stoney Trail NW | 51.17402, -114.09245 | ok | unclear | ok | ok | ok | 2026-12-28 | Bare ground at both ends, but the road goes on beyond it. |
| Z788 | 1 Street NE over Stoney Trail NE | 51.17352, -114.06917 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z789 | Deerfoot Trail NE over Stoney Trail NE | 51.17397, -114.00095 | ok | **BAD** | ok | ok | ok | 2026-12-29 | The south deck covered only two thirds of the road, with a piece of the sim's bridge beside it. Widened from 15 to 22 m. [photos](in-sim/review/Z789.jpg) |
| Z790 | Ramp over Deerfoot Trail NE | 51.17311, -114.00088 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z791 | Ramp over Stoney Trail NE | 51.17405, -113.99728 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z792 | Beddington Trail NW over Stoney Trail NW | 51.15686, -114.11629 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z793 | Stoney Trail NW over West Nose Creek | 51.15895, -114.11315 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z794 | Stoney Trail NW over West Nose Creek | 51.15858, -114.11248 | ok | **BAD** | ok | ok | ok | 2026-12-29 | The main deck covered only half of the road, with a broken piece of the sim's bridge beside it. Widened from 10 to 20 m (not built yet). [photos](in-sim/review/Z794.jpg) |
| Z795 | Sarcee Trail NW over Stoney Trail NW | 51.15182, -114.16552 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows at the west end of the north deck. [photos](in-sim/review/Z795.jpg) |
| Z796 | Shaganappi Trail NW over Stoney Trail NW | 51.15237, -114.14086 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z797 | Ramp over Stoney Trail NE | 51.15441, -113.92126 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A small patch of ground shows on the east approach. [photos](in-sim/review/Z797.jpg) |
| Z798 | Footbridge over Stoney Trail NW | 51.13847, -114.21291 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z799 | Country Hills Boulevard Northwest over Stoney Trail NW | 51.14462, -114.20336 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows where the east approach meets the deck. [photos](in-sim/review/Z799.jpg) |
| Z800 | Ramp over Stoney Trail NE | 51.13654, -113.92122 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z801 | Ramp over Northwest Line | 51.13262, -114.23129 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z802 | Crowchild Trail NW over Stoney Trail NW | 51.13116, -114.22761 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z803 | Crowchild Trail NW over a ramp | 51.13023, -114.22530 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z804 | 80 Avenue NE over Stoney Trail NE | 51.12524, -113.92125 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z805 | Footbridge over Stoney Trail NW | 51.12483, -114.23132 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z806 | Stoney Trail NW over Scenic Acres Link NW | 51.11850, -114.23088 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z807 | Nose Hill Drive NW over Stoney Trail NW | 51.10672, -114.22467 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z808 | Stoney Trail NW over Bow River | 51.09832, -114.23217 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z809 | Stoney Trail NW over Laggan Subdivision | 51.10253, -114.22817 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on the west approach of the north deck. [photos](in-sim/review/Z809.jpg) |
| Z810 | McKnight Boulevard NE over Stoney Trail NE | 51.09681, -113.91848 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z811 | Ramp over a ramp | 51.08911, -114.24055 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z812 | Ramp over a ramp | 51.08993, -114.23575 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z813 | Ramp over 16 Avenue NW | 51.08853, -114.23525 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z815 | Stoney Trail NW over 16 Avenue NW | 51.08858, -114.23258 | ok | ok | ok | ok | ok | 2026-12-29 | The sim's photo is from while the second bridge was being built. |
| Z820 | Ramp over 16 Avenue NW | 51.08793, -114.22759 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Ground shows through both approaches near the deck. [photos](in-sim/review/Z820.jpg) |
| Z823 | Ramp over 16 Avenue NE | 51.06692, -113.92418 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z824 | Ramp over a ramp | 51.06892, -113.92403 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z825 | Stoney Trail NE over a ramp | 51.06897, -113.92080 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z826 | Stoney Trail NE over 16 Avenue NE | 51.06694, -113.92048 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z827 | Stoney Trail NE over a ramp | 51.06886, -113.92009 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The deck stopped short of the east bank and had no approach there. Lengthened by 12 m, with an approach (not built yet). [photos](in-sim/review/Z827.jpg) |
| Z828 | Ramp over 16 Avenue NE | 51.06695, -113.91721 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z829 | Ramp over a ramp | 51.06526, -113.91691 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z830 | Stoney Trail NE over Three Hills Subdivision | 51.05643, -113.92079 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z831 | Stoney Trail NE over a ramp | 51.06483, -113.92060 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z832 | Stoney Trail NE over Three Hills Subdivision | 51.05683, -113.92015 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on the deck near its east end. [photos](in-sim/review/Z832.jpg) |
| Z835 | 17 Avenue SE over Stoney Trail SE | 51.03775, -113.92126 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Patches of ground show at the joints of both decks. [photos](in-sim/review/Z835.jpg) |
| Z838 | Peigan Trail SE over Stoney Trail SE | 51.01561, -113.92122 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows at the west joint of the north deck. [photos](in-sim/review/Z838.jpg) |
| Z839 | 69 Street SW over Stoney Trail SW | 51.01409, -114.19571 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z840 | Westhills Way SW over Glenmore Trail SW | 51.00866, -114.17442 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z841 | Ramp over Local Road | 51.00884, -114.17007 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z842 | Glenmore Trail SW over Stoney Trail SW | 51.00700, -114.16913 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z843 | Stoney Trail SW over Sarcee Trail SW | 51.00554, -114.16690 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z844 | Glenmore Trail SW over Sarcee Trail SW | 51.00799, -114.16458 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z845 | Stoney Trail SE over Drumheller Subdivision | 51.00850, -113.92157 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z846 | Tsuut'ina Parkway over Stoney Trail SW | 51.00103, -114.16560 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z847 | Ramp over road | 51.00429, -114.16359 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z848 | 61 Avenue SE over Stoney Trail SE | 50.99795, -113.92158 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z849 | Weaselhead Road over Elbow River | 50.99267, -114.16911 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z850 | Tsuut'ina Trail over Elbow River | 50.99258, -114.16803 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z851 | Tsuut'ina Trail over Elbow River | 50.99242, -114.16641 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z852 | Ramp over Tsuut'ina Trail | 50.97583, -114.15694 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z853 | Glenmore Trail SE over Stoney Trail SE | 50.97956, -113.92027 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A small patch of ground shows on the east approach. [photos](in-sim/review/Z853.jpg) |
| Z854 | Stoney Trail SE over Western Headworks Main Canal | 50.97327, -113.92032 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A thin strip of ground shows at the east joint of the south deck. [photos](in-sim/review/Z854.jpg) |
| Z855 | Ramp over Buffalo Run Boulevard | 50.94950, -114.14411 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z856 | Tsuut'ina Trail over Buffalo Run Boulevard | 50.95174, -114.14141 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z857 | Footbridge over Stoney Trail | 50.94537, -114.14107 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z858 | Ramp over Buffalo Run Boulevard | 50.95168, -114.13944 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z859 | Stoney Trail SE over Brooks Subdivision | 50.95251, -113.92059 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Patches of ground show at the west joint and near the east end of the south deck. [photos](in-sim/review/Z859.jpg) |
| Z860 | Ramp over 114 Avenue SE | 50.94763, -113.92046 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Patches of ground show on both decks near the east end. [photos](in-sim/review/Z860.jpg) |
| Z861 | 114 Avenue SE over creek | 50.94767, -113.91550 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Patches of ground show on both approaches of the south deck, which are wider than the road there. [photos](in-sim/review/Z861.jpg) |
| Z862 | 130 Avenue SW over Stoney Trail | 50.93635, -114.14108 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z863 | Tsuut'ina Trail over Fish Creek | 50.92884, -114.14207 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z864 | Tsuut'ina Trail over Fish Creek | 50.92885, -114.14032 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z865 | Fish Creek Boulevard SW over Stoney Trail SW | 50.92010, -114.13220 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z866 | 162 Avenue SW over Stoney Trail SW | 50.90671, -114.12965 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z867 | 52 Street SE over Stoney Trail SE | 50.90502, -113.94723 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z868 | Rotary/Mattamy Greenway (south) | 50.90972, -113.92066 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z869 | Highway 22X over Stoney Trail SE | 50.90775, -113.91174 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z870 | Ramp over Stoney Trail SE | 50.91066, -113.90901 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z871 | 88 Street SE over Highway 22X | 50.90682, -113.90712 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z872 | Ramp over Stoney Trail SW | 50.89835, -114.12639 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z873 | Ramp over Macleod Trail SE | 50.89516, -114.05579 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z874 | Cranston Boulevard SE over Stoney Trail SE | 50.89709, -113.99181 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z875 | Ramp over a ramp | 50.89752, -113.98091 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z876 | Ramp over Stoney Trail SE | 50.89968, -113.97799 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z877 | Stoney Trail SE over Deerfoot Trail SE | 50.90009, -113.97533 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z878 | Ramp over Deerfoot Trail SE | 50.90177, -113.97530 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z879 | Ramp over Highway 2 | 50.89680, -113.97476 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z880 | Ramp over Stoney Trail SE | 50.90042, -113.97165 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z881 | Ramp over Stoney Trail SE | 50.90054, -113.97003 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z882 | Ramp over Spruce Meadows Trail SW | 50.89132, -114.12483 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z883 | Spruce Meadows Trail SW over Stoney Trail SW | 50.89354, -114.11409 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z884 | James McKevitt Road SW over Stoney Trail SW | 50.89384, -114.09355 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z885 | Ramp over a ramp | 50.89358, -114.08045 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z886 | 6 Street SW over Stoney Trail SW | 50.89259, -114.07164 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z887 | Stoney Trail SE over Aldersyde Subdivision | 50.89292, -114.06531 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z888 | Stoney Trail SE over Aldersyde Subdivision | 50.89245, -114.06505 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z889 | Ramp over a ramp | 50.89201, -114.05944 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z890 | Stoney Trail SE over a ramp | 50.89278, -114.05936 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z891 | Ramp over Macleod Trail SE | 50.89460, -114.05571 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z892 | Stoney Trail SE over Macleod Trail S | 50.89272, -114.05464 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z893 | Ramp over Macleod Trail S | 50.89136, -114.05363 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z894 | Stoney Trail SE over a ramp | 50.89310, -114.05006 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z895 | Chaparral Boulevard SE over Stoney Trail SE | 50.89282, -114.02511 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows where the east approach meets the deck. [photos](in-sim/review/Z895.jpg) |
| Z896 | Stoney Trail SE over Bow Bottom Trail SE | 50.89410, -114.00966 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z898 | Country Hills Boulevard NE over Deerfoot Trail NE | 51.15444, -114.01781 | **BAD** | unclear | unclear | unclear | unclear | 2026-12-29 | Our model does not show; the sim's own bridge stands there instead, as at Z906 and Z907. To be looked at again after the next build. [photos](in-sim/review/Z898.jpg) |
| Z899 | 96 Avenue NE over Nose Creek | 51.14211, -114.04096 | **BAD** | unclear | unclear | unclear | unclear | 2026-12-29 | Our model does not show; the sim's own bridge stands there instead, as at Z906 and Z907. To be looked at again after the next build. [photos](in-sim/review/Z899.jpg) |
| Z900 | Deerfoot Trail NE over Airport Trail NE | 51.14111, -114.03513 | **BAD** | unclear | unclear | unclear | unclear | 2026-12-29 | Our model does not show; the sim's own bridge stands there instead, as at Z906 and Z907. To be looked at again after the next build. [photos](in-sim/review/Z900.jpg) |
| Z901 | Ramp over Red Deer Subdivision | 51.12515, -114.04757 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z902 | Beddington Trail NE over Red Deer Subdivision | 51.12592, -114.04688 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z903 | 64 Avenue NE over Red Deer Subdivision | 51.11056, -114.04959 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z904 | Red Deer Subdivision over Nose Creek | 51.10792, -114.04900 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z905 | 64 Avenue NE over Deerfoot Trail NE | 51.11055, -114.04700 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows across the west approach. [photos](in-sim/review/Z905.jpg) |
| Z906 | McKnight Boulevard NE over Red Deer Subdivision | 51.09606, -114.04594 | **BAD** | unclear | unclear | unclear | unclear | 2026-12-29 | Our model does not show; the sim's own bridge stands there instead. The model is in the package. To be photographed again after the next build. [photos](in-sim/review/Z906.jpg) |
| Z907 | McKnight Boulevard NE over Deerfoot Trail NE | 51.09607, -114.04092 | **BAD** | unclear | unclear | unclear | unclear | 2026-12-29 | Our model does not show; the sim's own bridge stands there instead. The model is in the package. To be photographed again after the next build. [photos](in-sim/review/Z907.jpg) |
| Z908 | 32 Avenue NE over Red Deer Subdivision | 51.08147, -114.03817 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z909 | 32 Avenue NE over Deerfoot Trail NE | 51.08149, -114.03401 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows across the east approaches. [photos](in-sim/review/Z909.jpg) |
| Z910 | 16-32 Deerfoot Pedestrian Overpass | 51.07517, -114.02776 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z911 | 16 Avenue NE over Red Deer Subdivision | 51.06731, -114.03032 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z912 | 16 Avenue NE over Red Deer Subdivision | 51.06652, -114.02995 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z913 | 16 Avenue NE over Deerfoot Trail NE | 51.06634, -114.02711 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on the east approach. [photos](in-sim/review/Z913.jpg) |
| Z914 | 16 Avenue NE over Deerfoot Trail NE | 51.06742, -114.02706 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on the east approach. [photos](in-sim/review/Z914.jpg) |
| Z915 | 8 Avenue NE over Red Deer Subdivision | 51.05934, -114.02442 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Strips of ground show across both approaches. [photos](in-sim/review/Z915.jpg) |
| Z916 | Red Deer Subdivision over Nose Creek | 51.05626, -114.02298 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z917 | Memorial Drive NE over Nose Creek | 51.04829, -114.01975 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z918 | Footbridge over Nose Creek at Memorial Drive | 51.04729, -114.01969 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z919 | Memorial Drive SE over Deerfoot Trail NE | 51.04911, -114.01798 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The east approach shows only in part. [photos](in-sim/review/Z919.jpg) |
| Z920 | Memorial Drive SE over Deerfoot Trail SE | 51.04814, -114.01740 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z921 | Memorial Drive SE over a ramp | 51.04798, -114.01500 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z922 | Deerfoot Trail Overpass | 51.04606, -114.01415 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z923 | Red Deer Subdivision over Bow River | 51.04451, -114.01883 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z924 | 17 Avenue SE over Deerfoot Trail SE | 51.03711, -114.00485 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z925 | 17 Avenue Transitway over Deerfoot Trail SE | 51.03567, -114.00222 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on the approach between this deck and Z927's. [photos](in-sim/review/Z925.jpg) |
| Z926 | 17 Avenue SE over Western Headworks Main Canal | 51.03707, -114.00085 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z927 | 17 Avenue Transitway over Western Headworks Main Canal | 51.03639, -113.99994 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on the approach between this deck and Z925's. [photos](in-sim/review/Z927.jpg) |
| Z928 | Gosling Way SE over Western Headworks Main Canal | 51.02506, -114.00096 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z929 | Deerfoot Trail SE over Western Headworks Main Canal | 51.02615, -113.99955 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows where the west approach meets the north deck. [photos](in-sim/review/Z929.jpg) |
| Z930 | Ramp over Deerfoot Trail SE | 51.01688, -114.00417 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z931 | Gosling Way SE over Deerfoot Trail SE | 51.02337, -114.00089 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z932 | Calgary Industrial Line over Deerfoot Trail SE | 51.00789, -114.02576 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z933 | Deerfoot Trail SE over Bow River | 51.00852, -114.01906 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z934 | Ogden Road SE over Bow River | 51.01316, -114.01323 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z935 | G.T.P. Line over Bow River | 51.01429, -114.01201 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z936 | 50 Avenue SE over Brooks Subdivision | 51.00890, -114.01009 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows across the east approach. [photos](in-sim/review/Z936.jpg) |
| Z937 | G.T.P. Line over Western Headworks Main Canal | 51.01286, -114.00996 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z938 | Deerfoot Trail SE over Brooks Subdivision | 51.01057, -114.00996 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Small patches of ground show on the east approach. [photos](in-sim/review/Z938.jpg) |
| Z939 | Ramp over Deerfoot Trail SE | 51.01470, -114.00539 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z940 | Glenmore Trail SE over 11 Street SE | 50.99411, -114.03953 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z941 | Heritage Drive SE over Deerfoot Trail SE | 50.98712, -114.03517 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows on the east approach, just past the deck. [photos](in-sim/review/Z941.jpg) |
| Z942 | Deerfoot Trail SE over Glenmore Trail SE | 50.99313, -114.03491 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z943 | Deerfoot Trail ramp near Heritage Meadows | 50.97651, -114.04147 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Both approaches show in patches. [photos](in-sim/review/Z943.jpg) |
| Z944 | Deerfoot Trail SE over Heritage Meadows Way SE | 50.98268, -114.03733 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z945 | Southland Drive SE over Deerfoot Trail SE | 50.96746, -114.03357 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on each approach. [photos](in-sim/review/Z945.jpg) |
| Z948 | Bow Bottom Trail SE over Deerfoot Trail ramps | 50.95011, -114.02666 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The ramps between the bridges show only in patches. [photos](in-sim/review/Z948.jpg) |
| Z949 | Deerfoot Trail SE over a ramp | 50.95374, -114.02640 | ok | **BAD** | ok | ok | ok | 2026-12-29 | Deck stands beside the sim's own bridge: OSM has the lanes as they are after the Deerfoot widening, the sim's photo is older. [photos](in-sim/review/Z949.jpg) |
| Z951 | Deerfoot Trail SE over Bow River | 50.95227, -114.02016 | ok | **BAD** | ok | ok | ok | 2026-12-29 | Deck covers only one half of the sim's own bridge, and broken pieces of that show under and beside it. OSM's lanes are newer than the sim's photo. [photos](in-sim/review/Z951.jpg) |
| Z952 | Douglasdale Boulevard SE over Deerfoot Trail SE | 50.94895, -114.00423 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows at the east end of the north deck. [photos](in-sim/review/Z952.jpg) |
| Z953 | Ramp over Deerfoot Trail SE | 50.94471, -113.98210 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z954 | Ramp over Deerfoot Trail SE | 50.94333, -113.97971 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z955 | 130 Avenue SE over Deerfoot Trail SE | 50.93190, -113.97547 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z956 | McKenzie Towne Boulevard SE over Deerfoot Trail SE | 50.91642, -113.97539 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z957 | Ramp over Highway 2 | 50.88750, -113.96925 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Small patches of ground show through the west approach. [photos](in-sim/review/Z957.jpg) |
| Z958 | Seton Boulevard SE over Deerfoot Trail SE | 50.88041, -113.96569 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A small patch of ground shows where the east approach meets the south deck. [photos](in-sim/review/Z958.jpg) |
| Z959 | 212 Avenue SE over Deerfoot Trail SE | 50.86609, -113.96278 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z960 | Deerfoot Trail SE over Bow River | 50.85425, -113.97071 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z961 | Dunbow Road over Highway 2 | 50.83389, -113.97772 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Ground shows through both approaches in patches. [photos](in-sim/review/Z961.jpg) |
| Z962 | Macleod Trail over Highway 2 | 50.81723, -113.98717 | ok | ok | ok | ok | ok | 2026-12-29 | The seam in the ground colour is the sim's own. |
| Z963 | Highway 2A over Highway 2 | 50.79870, -113.96797 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground shows in a strip where the east approach meets the deck. [photos](in-sim/review/Z963.jpg) |
| Z964 | Highway 2 over Sheep River | 50.71285, -113.88218 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z965 | Highway 7 East over Highway 2 | 50.69705, -113.88220 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A small patch of ground shows through the west approach. [photos](in-sim/review/Z965.jpg) |
| Z966 | Highway 2 over Highwood River | 50.66834, -113.86226 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z967 | Highway 2 over Highwood River | 50.66901, -113.86124 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground comes up through the deck near the east end. [photos](in-sim/review/Z967.jpg) |
| Z968 | Highway 2 over Aldersyde Subdivision | 50.64699, -113.83656 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground covers half of each deck. [photos](in-sim/review/Z968.jpg) |
| Z969 | 498 Avenue E over Highway 2 | 50.60122, -113.82890 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground covers both ends of the deck, about 20 m each. [photos](in-sim/review/Z969.jpg) |
| Z970 | Highway 23 over Highway 2 | 50.57205, -113.82830 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground shows in a strip where the east approach meets the deck. [photos](in-sim/review/Z970.jpg) |
| Z971 | Highway 2 over Little Bow River | 50.54160, -113.82810 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The sim's ground shows in a strip where the west approach meets the north deck. [photos](in-sim/review/Z971.jpg) |
| Z972 | Highway 2 over Mosquito Creek | 50.37290, -113.79848 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z973 | Township Road 164 over Mosquito Creek | 50.36813, -113.78979 | ok | ok | ok | n/a | **BAD** | 2026-12-29 | Gravel road, deck drawn as paved. Changed in the next build. [photos](in-sim/review/Z973.jpg) |
| Z974 | Trans-Canada Highway over Bear Hill Road | 51.16199, -114.76931 | ok | ok | ok | ok | ok | 2026-12-29 | Only this carriageway is ours; the other one has the sim's own bridge. |
| Z975 | Mînî Thnî Road over Trans-Canada Highway | 51.14774, -114.84333 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Both approaches show only in patches. [photos](in-sim/review/Z975.jpg) |
| Z976 | Township Road over Trans-Canada Highway | 51.13161, -114.93871 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Strips of ground show where both approaches meet the deck. [photos](in-sim/review/Z976.jpg) |
| Z977 | Kananaskis Trail over Trans-Canada Highway | 51.10383, -115.02054 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z978 | Trans-Canada Highway over Kananaskis River | 51.08578, -115.05451 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z979 | Trans-Canada Highway over Jumping Pound Creek | 51.09143, -114.54331 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z980 | Jumping Pound Road over Trans-Canada Highway | 51.08828, -114.53567 | ok | **BAD** | ok | ok | ok | 2026-12-29 | About 3 m off the road. Moved in the next build. [photos](in-sim/review/Z980.jpg) |
| Z981 | Range Road 42 over Trans-Canada Highway | 51.08672, -114.46690 | ok | **BAD** | ok | ok | ok | 2026-12-29 | About 3 m west of the road. Moved in the next build. [photos](in-sim/review/Z981.jpg) |
| Z982 | Range Road 33 over Trans-Canada Highway | 51.08860, -114.35049 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The east approach shows only in patches. [photos](in-sim/review/Z982.jpg) |
| Z983 | Old Banff Coach Road SW over Trans-Canada Highway | 51.08865, -114.30395 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on the east approach. [photos](in-sim/review/Z983.jpg) |
| Z986 | Highway 1X over Trans-Canada Highway | 51.07816, -115.05732 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows where the east approach meets the deck. [photos](in-sim/review/Z986.jpg) |
| Z987 | Footbridge near 16 Avenue NW, Bowness | 51.08255, -114.21941 | ok | unclear | ok | ok | ok | 2026-12-29 | The east approach ends in the grass among the sim's tall tree shapes; no path is visible there. [photos](in-sim/review/Z987.jpg) |
| Z988 | Ramp over Na'a Drive SW | 51.07785, -114.18970 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Both approaches show only in patches. [photos](in-sim/review/Z988.jpg) |
| Z989 | Sarcee Trail SW over 16 Avenue NW | 51.08033, -114.18917 | ok | ok | ok | ok | ok | 2026-12-29 | A thin dark line shows at the east joint. |
| Z990 | Sarcee Trail ramps at 16 Avenue NW | 51.07837, -114.18840 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z991 | Laggan Subdivision over 16 Avenue NW | 51.07847, -114.18221 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z992 | 16 Avenue NW over Bow River | 51.07714, -114.17712 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A small patch of ground shows on the east approach. [photos](in-sim/review/Z992.jpg) |
| Z993 | Bowness Road NW over Bow River | 51.07881, -114.17230 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A small patch of ground shows on the west approach. [photos](in-sim/review/Z993.jpg) |
| Z994 | 16 Avenue NW over Bowness Road NW | 51.06597, -114.15164 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows across the east approach. [photos](in-sim/review/Z994.jpg) |
| Z995 | 16 Avenue NW over Shaganappi Trail NW | 51.06610, -114.14791 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z996 | University Boulevard NW over 16 Avenue NW | 51.06654, -114.14104 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z997 | Stadium Pedestrian Bridge over 16 Avenue NW | 51.06824, -114.13036 | ok | ok | unclear | unclear | ok | 2026-12-29 | The ramp passes through a lumpy shape the sim has beside the road; it can't be seen what that is. [photos](in-sim/review/Z997.jpg) |
| Z998 | 16 Avenue NW over University Drive NW | 51.06773, -114.12253 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z999 | 16 Avenue NW over Crowchild Trail NW | 51.06704, -114.11796 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1000 | 16 Avenue Overpass, North Hill | 51.06718, -114.11182 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1001 | Footbridge over 16 Avenue NW | 51.06693, -114.10130 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1002 | 16 Avenue NW over 14 Street NW | 51.06692, -114.09474 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1003 | 16 Avenue NE over Barlow Trail NE | 51.06695, -114.00165 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A patch of ground shows on the east approach of the north deck. [photos](in-sim/review/Z1003.jpg) |
| Z1004 | Sunridge Way NE over a ramp | 51.06804, -113.98263 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z1005 | 36 Street NE over 16 Avenue NE | 51.06694, -113.98175 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Strips of ground show across both approaches of the north deck. [photos](in-sim/review/Z1005.jpg) |
| Z1006 | 52 Street NE over 16 Avenue NE | 51.06694, -113.95848 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1007 | Trans-Canada Highway over Three Hills Subdivision | 51.06685, -113.90413 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1008 | Harry Boothman Bridge over Bow River | 51.06434, -114.15402 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1009 | Crowchild Trail NW over University Drive NW | 51.06270, -114.11806 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1010 | Footbridge over CTrain Red Line, SAIT | 51.06493, -114.10044 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1011 | 14 Avenue NW over 14 Street NW | 51.06434, -114.09474 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1012 | Lac des Arcs Drive over Trans-Canada Highway | 51.04951, -115.16356 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1013 | Trans-Canada Highway over Chestermere Boulevard | 51.05252, -113.81226 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Patches of ground show on the east approaches of two decks. [photos](in-sim/review/Z1013.jpg) |
| Z1014 | Drumheller Subdivision over Trans-Canada Highway | 51.03773, -113.72074 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z1015 | Highway 9 over Trans-Canada Highway | 51.03775, -113.67940 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Strips of ground show across both approaches. [photos](in-sim/review/Z1015.jpg) |
| Z1016 | Trans-Canada Highway over creek | 51.03773, -113.30095 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1017 | Range Road 262 over a canal | 51.03400, -113.53991 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Specks of ground through the deck, and 2 m off the road. Raised and moved in the next build. [photos](in-sim/review/Z1017.jpg) |
| Z1018 | 85 Street NW over Bow River | 51.09876, -114.21037 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1019 | CPKC Laggan Subdivision over Bow River | 51.09862, -114.20128 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z1020 | Prince's Island Bridge over Bow River | 51.05694, -114.06930 | ok | ok | ok | **BAD** | ok | 2026-12-29 | The west approach runs on through a building; the approach is now left out (not built yet). [photos](in-sim/review/Z1020.jpg) |
| Z1021 | Crowchild Trail SW over Bow River | 51.04664, -114.11474 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows across the west approach. [photos](in-sim/review/Z1021.jpg) |
| Z1022 | 14 Street NW over Bow River | 51.04806, -114.09471 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Thin patches of ground show across both approaches. [photos](in-sim/review/Z1022.jpg) |
| Z1023 | CTrain Red Line over Bow River | 51.05171, -114.08358 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z1024 | Memorial Drive ramp over Bow River | 51.05097, -114.05165 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1025 | 5 Avenue SE and CTrain Blue Line over Bow River | 51.04939, -114.05016 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1026 | Footbridge over Elbow River | 51.03581, -114.06538 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1027 | 1 Street SE over Elbow River | 51.03593, -114.06127 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1028 | Footbridge over Elbow River | 51.03652, -114.04982 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1029 | Service road over Elbow River | 51.03861, -114.04862 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1030 | MacDonald Avenue SE over Elbow River | 51.04132, -114.04461 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1031 | 9 Avenue SE and CPKC Railway over Elbow River | 51.04337, -114.04297 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z1032 | Elbow River Traverse | 51.04461, -114.04198 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1033 | 12 Street SE over Bow River | 51.04369, -114.03262 | ok | ok | **BAD** | ok | ok | 2026-12-29 | Patches of ground show on the west approach. [photos](in-sim/review/Z1033.jpg) |
| Z1034 | 17 Avenue SE over Bow River | 51.03726, -114.01311 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows where the east approach meets the north deck. [photos](in-sim/review/Z1034.jpg) |
| Z1035 | 4 Street SW over Elbow River | 51.02916, -114.07153 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1036 | 25 Avenue SW over Elbow River | 51.03041, -114.06360 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1037 | Macleod Trail SE and CTrain over Elbow River | 51.03420, -114.05896 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z1038 | Stampede Trail SE over Elbow River | 51.03255, -114.05683 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The west approach shows only in part. [photos](in-sim/review/Z1038.jpg) |
| Z1039 | Service road over Elbow River | 51.03073, -114.05080 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1040 | Service road over Elbow River | 51.03112, -114.05053 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1041 | Highway 8 over Elbow River | 51.01751, -114.24161 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| Z1043 | Riverdale Bridge over Elbow River | 51.01887, -114.08314 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1044 | Elbow Drive SW over Elbow River | 51.01777, -114.07796 | ok | ok | **BAD** | ok | ok | 2026-12-29 | A strip of ground shows where the east approach meets the deck. [photos](in-sim/review/Z1044.jpg) |
| Z1045 | Rideau Bridge over Elbow River | 51.02495, -114.07767 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1046 | Sandy Beach Bridge over Elbow River | 51.01211, -114.09218 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1047 | Glenmore Trail SW over Elbow River | 50.99547, -114.09981 | ok | ok | ok | ok | ok | 2026-12-29 | The road widens at the west end; the sim's own road shows beside our approach. |
| Z1048 | Footbridge over Elbow River | 51.00017, -114.09732 | ok | ok | ok | ok | ok | 2026-12-29 | The dam walkway sits on the sim's own dam. |
| Z1049 | Calgary Industrial Line over Bow River | 51.00433, -114.02183 | ok | ok | ok | n/a | ok | 2026-12-29 |  |
| Z1050 | Rotary/Mattamy Greenway over Elbow River | 50.99153, -114.14657 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1051 | Glenmore Trail SE over Bow River | 50.98681, -114.02476 | ok | ok | **BAD** | ok | ok | 2026-12-29 | The west approach shows only in patches. [photos](in-sim/review/Z1051.jpg) |
| Z1052 | Eric Harvie Bridge over Bow River | 50.96973, -114.02575 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1053 | Sue Higgins Pedestrian Bridge over Bow River | 50.94086, -114.01111 | ok | ok | ok | ok | ok | 2026-12-29 |  |
| Z1054 | Fish Creek Park Bridge 14 over Bow River | 50.91121, -113.99955 | ok | ok | ok | ok | ok | 2026-12-29 |  |
