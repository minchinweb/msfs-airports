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

**Progress:** 384 of 384 checked, 326 with a problem.

| Code | Site | Position | Loads | Lines up | No bump | Side roads clear | Palette match | Checked | Notes, photos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R306 | High Level Bridge | 53.52926, -113.51157 | ok | **BAD** | ok | ok |  | 2026-12-28 | South end: the road deck stops in the trees, beside the sim's own road and streetcar track, so it joins neither. North end: the deck stops short of the road, which carries on a little to the south-east. No ground under the span. [photos](in-sim/review/R306.jpg) |
| R305 | Dudley B. Menzies Bridge | 53.52975, -113.51245 | ok | **BAD** | ok | ok |  | 2026-12-28 | South end: strips of grass come up through the track bed between the portal and the bridge. North portal is good. River clear. [photos](in-sim/review/R305.jpg) |
| R307 | Walterdale Bridge | 53.52838, -113.50170 | ok | **BAD** | ok | ok |  | 2026-12-28 | Both ends stop in the construction site that the sim's imagery shows, so no road reaches the bridge. Two broken pieces of the old 1913 truss still stand in the river just upstream, with smeared ground under them. [photos](in-sim/review/R307.jpg) |
| R311 | Dawson Bridge | 53.54874, -113.46720 | ok | ok | ok | **BAD** |  | 2026-12-28 | West end: the pale green slope covers the lane that runs north from the bridge end. East end: the slope's edge covers part of the road and stops in a square step. The slopes are much paler than the ground around them. The river is clear. [photos](in-sim/review/R311.jpg) |
| R309 | Low Level Bridge | 53.53796, -113.48667 | ok | ok | ok | ok |  | 2026-12-28 |  |
| R308 | James MacDonald Bridge | 53.53578, -113.48853 | ok | **BAD** | **BAD** | ok |  | 2026-12-28 | A wall of ground stands across the whole river along the north side of the span, from the water to deck height ([close-up](in-sim/review/R308-wall.jpg)): the sim's own bridge, left over. East end: both decks stop about 10 m short of our approach roads (N260), with the sim's paler road showing in the gap. West end is good. [photos](in-sim/review/R308.jpg) |
| N258 | Grierson Hill Bridge | 53.53856, -113.48879 | ok | ok | ok | **BAD** |  | 2026-12-28 | The south slope of the east approach covers part of the road beside it (Grierson Hill, towards the footbridge), and the approach stops square in the middle of the lanes. The slopes are a flat pale green. [photos](in-sim/review/N258.jpg) |
| N259 | Rossdale Road Bridge | 53.53772, -113.49313 | ok | ok | **BAD** | ok |  | 2026-12-28 | Plan and height match at both ends, but the sim's ground pokes up through our road in two places, on the approaches just either side of the span. [photos](in-sim/review/N259.jpg) |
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
| H52 | Sherwood Park Cloverleaf | 53.51300, -113.34400 | ok | ok | **BAD** | ok |  | 2026-12-28 | All three bridges line up with the roads. The approaches break up into patches, with the sim's ground through them, and so do the loop ramps. Pale slopes stand out beside the flyover ramp. [photos](in-sim/review/H52.jpg) |
| H39 | Henday / Yellowhead west | 53.57400, -113.66200 | ok | ok | **BAD** | ok |  | 2026-12-28 | The four main decks and the ring of ramp bridges line up. The ramps between the bridges show only in patches, and the large pale slopes beside them have holes where the sim's ground is higher. [photos](in-sim/review/H39.jpg) |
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
| B410 | Gerry Wright Operations and Maintenance Facility | 53.48686, -113.43944 | ok | ok | **BAD** | n/a | **BAD** | 2026-12-28 | Walls a plastic bright blue, roof pure white. Yard tracks show only in patches through the ground. [photos](in-sim/review/B410.jpg) |
| B411 | Lewis Farms Storage Facility | 53.52149, -113.66446 | ok | ok | n/a | n/a | **BAD** | 2026-12-28 | Yard surface a flat bright cream. [photos](in-sim/review/B411.jpg) |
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
| T135 | Anthony Henday Drive LRT bridge | 53.43480, -113.52493 | **BAD** | n/a | n/a | n/a | n/a | 2026-12-28 | No bridge to be seen in any view: only the open highway and fields. [photos](in-sim/review/T135.jpg) |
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
| H47E | Henday over Victoria Trail and CN | 53.62720, -113.37520 | ok | **BAD** | ok | ok |  | 2026-12-28 | SERIOUS: every Henday lane goes over a steep hump by the CN bridge, under a power line; see [steep roads](in-sim/review/steep-roads.jpg). Roads elsewhere show only in patches. [photos](in-sim/review/H47E.jpg) |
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
| Q96 | QE2 / Airport Road | 53.30880, -113.54890 | ? | ? | ? | ? | ? | 2026-12-28 | The photos show the sim's own bridge; our model is placed but not visible. Look again up close. (Its deck color is the sim's own, and is the target for ours.) |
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
| Q97 | QE2 / Highway 19 | 53.33790, -113.54890 | ? | ? | ? | ? | ? | 2026-12-28 | As Q96: the photos show the sim's own bridge, not ours. Look again up close. |
| Q100 | Calgary Trail / Ellerslie Road | 53.42480, -113.49310 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark deck, lime slopes at the corners. [photos](in-sim/review/Q100.jpg) |
| Q101 | Calgary Trail / 23 Avenue | 53.45390, -113.49210 | ok | ok | ok | **BAD** | **BAD** | 2026-12-28 | SERIOUS: a tall lime wedge of fill stands between the two spans on both roads and covers the road and track that pass there; more large slopes at the east end reach the parking lot. [photos](in-sim/review/Q101.jpg) |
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
| Z419 | Main Street, Ardrossan | 53.55280, -113.14070 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | The ground shows through the road near the east end. [photos](in-sim/review/Z419.jpg) |
| Y420 | CN over Highway 16, Bremner | 53.57050, -113.25610 | ok | ok | ok | n/a | **BAD** | 2026-12-28 | Ties orange. [photos](in-sim/review/Y420.jpg) |
| Z421 | CN yard over 97 Street | 53.58360, -113.49200 | ok | **BAD** | **BAD** | n/a | **BAD** | 2026-12-28 | SERIOUS: the sim's ground covers the middle of the deck, so only the two ends of it show. Plain pinkish beige deck. [photos](in-sim/review/Z421.jpg) |
| Z422 | Range Road 231 over CN | 53.57450, -113.26860 | ok | ok | ok | ok | **BAD** | 2026-12-28 | New embankment is right but a flat bright lime; dark road. [photos](in-sim/review/Z422.jpg) |
| Z423 | Range Road 224 over CN | 53.55550, -113.19700 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Timber deck bright orange; the ground shows through both approaches; the road there is gravel, not asphalt. [photos](in-sim/review/Z423.jpg) |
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
| Z435 | CN over Stoney Creek, Camrose 2 | 52.98640, -112.83920 | **BAD** | unclear | unclear | n/a | unclear | 2026-12-28 | No bridge to be seen in any photo: only the sim's parked train on the ground image. [photos](in-sim/review/Z435.jpg) |
| Z436 | CN over Stoney Creek, Camrose 3 | 52.97180, -112.84990 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast nearly white, large flat lime slopes. [photos](in-sim/review/Z436.jpg) |
| Z437 | CN over Stoney Creek, Camrose 4 | 52.96580, -112.85630 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast pinkish beige, large flat lime slopes. [photos](in-sim/review/Z437.jpg) |
| Z438 | CN over Stoney Creek, Camrose 5 | 52.95970, -112.85860 | ok | unclear | ok | ok | **BAD** | 2026-12-28 | The east end stops at the bank with no fill; ballast beige, lime slopes. [photos](in-sim/review/Z438.jpg) |
| Z439 | CN over Stoney Creek, Camrose 6 | 52.95600, -112.86420 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ballast beige, large flat lime slopes. [photos](in-sim/review/Z439.jpg) |
| Z440 | CPKC bridge at Gwynne, west | 52.98657, -113.21861 | ok | **BAD** | ok | ok | **BAD** | 2026-12-28 | Sits about 4 m south of the sim's track. Ties orange. [photos](in-sim/review/Z440.jpg) |
| Z441 | CPKC bridge at Gwynne, east | 52.98564, -113.20876 | ok | **BAD** | ok | ok | **BAD** | 2026-12-28 | Sits about 5 m south of the sim's track. Ties orange. [photos](in-sim/review/Z441.jpg) |
| Z442 | Highway 13 over CPKC, Bittern Lake | 53.00583, -113.06786 | ok | ok | **BAD** | n/a | **BAD** | 2026-12-28 | A mound of ground comes up through the deck near the west end; dark road. [photos](in-sim/review/Z442.jpg) |
| Z443 | CPKC over 63 Avenue | 53.49990, -113.49140 | **BAD** | ok | ok | ok | **BAD** | 2026-12-28 | The first two photos show no deck, only the sim's sagging track: it loads late. Ballast pinkish, ties orange. [photos](in-sim/review/Z443.jpg) |
| Z444 | CPKC over 13 Avenue | 53.44140, -113.48620 | ok | ok | **BAD** | n/a | **BAD** | 2026-12-28 | Ground shows through the track at both ends; ties orange. [photos](in-sim/review/Z444.jpg) |
| Z445 | CPKC over Blackmud Creek | 53.37960, -113.51920 | ok | ok | **BAD** | n/a | **BAD** | 2026-12-28 | Ground shows through the track bed at both ends; ties orange, lime patch. [photos](in-sim/review/Z445.jpg) |
| Z446 | CPKC over Pipestone Creek, Millet | 53.07920, -113.46550 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange; the road bridge is greenish. [photos](in-sim/review/Z446.jpg) |
| Z447 | CPKC over Bigstone Creek | 53.03850, -113.43570 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, ballast pinkish, large flat lime slopes. [photos](in-sim/review/Z447.jpg) |
| Z448 | Highway 13 over CPKC, Wetaskiwin | 52.98891, -113.38149 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lines up; dark road. [photos](in-sim/review/Z448.jpg) |
| Z449 | CPKC over Whitemud Creek | 53.25770, -113.64980 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z449.jpg) |
| Z450 | CPKC bridge east of Calmar | 53.25770, -113.66790 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z450.jpg) |
| Z451 | CPKC over Conjuring Creek | 53.25750, -113.82770 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, loose lime patches. [photos](in-sim/review/Z451.jpg) |
| Z452 | CPKC bridge west of Calmar | 53.25750, -113.83610 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z452.jpg) |
| Z454 | Former railway bridge at Sunnybrook Creek | 53.18277, -114.23964 | unclear | unclear | unclear | unclear | **BAD** | 2026-12-28 | The camera did not move properly: only one photo shows the bridge, from right above. RETAKE. Deck a bright orange. [photos](in-sim/review/Z454.jpg) |
| Z455 | Former railway bridge near Breton | 53.15545, -114.41033 | unclear | unclear | unclear | unclear | **BAD** | 2026-12-28 | The camera did not move properly: only one photo shows the bridge, from right above. RETAKE. Deck a bright orange. [photos](in-sim/review/Z455.jpg) |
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
| Z470 | CN trestle west of Crozier Avenue | 53.68420, -113.54090 | ok | ok | **BAD** | n/a | **BAD** | 2026-12-28 | The ground shows through the track bed at the west end; ties orange, lime slopes. [photos](in-sim/review/Z470.jpg) |
| Z471 | CN over Crozier Avenue | 53.68700, -113.53300 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Lime slopes, ties orange, ballast beige. [photos](in-sim/review/Z471.jpg) |
| Z472 | CN over the Sturgeon River, Trestle Ridge | 53.70140, -113.53670 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Large flat lime slopes, ties orange. [photos](in-sim/review/Z472.jpg) |
| Z473 | CPKC over Pointe-aux-Pins Creek | 53.61630, -113.23020 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Ties orange, lime slopes. [photos](in-sim/review/Z473.jpg) |
| Z474 | CPKC over Ross Creek | 53.67680, -113.13130 | ok | ok | **BAD** | n/a | **BAD** | 2026-12-28 | The ground shows through the track at both ends; ties orange, lime slopes. [photos](in-sim/review/Z474.jpg) |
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
| K219 | Metro Line track MacEwan - Kingsway | 53.55303, -113.50057 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab broken up by the ground at the MacEwan curve. [photos](in-sim/review/K219.jpg) |
| K220 | Metro Line track Kingsway - NAIT, to the CYXD boundary | 53.56250, -113.50323 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K223 | Valley Line West track Lewis Farms - Anthony Henday Drive | 53.52271, -113.66530 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Ground shows between the platforms; garage lead a flat bright cream. [photos](in-sim/review/K223.jpg) |
| K224 | Valley Line West track Anthony Henday Drive - Aldergrove | 53.52113, -113.65224 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Ground covers parts of the slab at Aldergrove; edges wavy. [photos](in-sim/review/K224.jpg) |
| K225 | Valley Line West track Aldergrove - 87 Avenue guideway | 53.52138, -113.64199 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | As K224 at Aldergrove. [photos](in-sim/review/K225.jpg) |
| K226 | Valley Line West track 87 Avenue guideway - Meadowlark | 53.51946, -113.59814 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K227 | Valley Line West track Meadowlark - Glenwood | 53.52616, -113.59032 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K228 | Valley Line West track Glenwood - Jasper Place | 53.53568, -113.59030 | ok | ok | ok | ok | ok | 2026-12-28 | A little bright. |
| K229 | Valley Line West track Jasper Place - 149 Street | 53.54128, -113.58655 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| K230 | Valley Line West track 149 Street - 142 Street | 53.54193, -113.57250 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Holes in the slab at 142 Street; slab almost white beside brown pavement. [photos](in-sim/review/K230.jpg) |
| K231 | Valley Line West track 142 Street - Glenora | 53.54449, -113.55726 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Large holes in the slab at Glenora and 142 Street: the street shows through. [photos](in-sim/review/K231.jpg) |
| K232 | Valley Line West track Glenora - Groat Road | 53.54715, -113.54830 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Large holes in the slab between Glenora and Groat Road; orange ties on the bridge. [photos](in-sim/review/K232.jpg) |
| K233 | Valley Line West track Groat Road - 124 Street | 53.54752, -113.54109 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab at 124 Street; orange ties on the Groat Road bridge. [photos](in-sim/review/K233.jpg) |
| K234 | Valley Line West track 124 Street - 120 Street | 53.54641, -113.53229 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab at both stations. [photos](in-sim/review/K234.jpg) |
| K235 | Valley Line West track 120 Street - 116 Street | 53.54620, -113.52403 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab along the whole stretch. [photos](in-sim/review/K235.jpg) |
| K236 | Valley Line West track 116 Street - 112 Street | 53.54620, -113.51713 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab along the whole stretch. [photos](in-sim/review/K236.jpg) |
| K237 | Valley Line West track 112 Street - NorQuest | 53.54621, -113.50868 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab missing over long stretches; jagged pieces at the corner. [photos](in-sim/review/K237.jpg) |
| K238 | Valley Line West track NorQuest - Alex Decoteau | 53.54337, -113.50486 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab missing between the platforms at NorQuest. [photos](in-sim/review/K238.jpg) |
| K239 | Valley Line West track Alex Decoteau - 102 Street | 53.54305, -113.49866 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged slab; the sim's stretched photogrammetry stands next to 102 Street. [photos](in-sim/review/K239.jpg) |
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
| P149 | 102 Street stop | 53.54316, -113.49466 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | The street shows through between the platforms; spikes of the sim's photogrammetry go through the stop. [photos](in-sim/review/P149.jpg) |
| P150 | Churchill stop | 53.54345, -113.48982 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | The street shows through between the platforms. [photos](in-sim/review/P150.jpg) |
| P151 | Quarters stop | 53.54446, -113.48345 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab between the platforms. [photos](in-sim/review/P151.jpg) |
| P153 | Strathearn stop | 53.53174, -113.46299 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Slab and roofs a little too white. [photos](in-sim/review/P153.jpg) |
| P154 | Holyrood stop | 53.52717, -113.45739 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| P155 | Bonnie Doon stop | 53.51941, -113.45540 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Ground shows through at the west end of the platforms. [photos](in-sim/review/P155.jpg) |
| P156 | Avonmore stop | 53.51003, -113.45508 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| P158 | Millbourne/Woodvale stop | 53.47503, -113.43900 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Small holes in the slab. [photos](in-sim/review/P158.jpg) |
| P159 | Grey Nuns stop | 53.46275, -113.43462 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Small hole in the slab. [photos](in-sim/review/P159.jpg) |
| P160 | Mill Woods stop | 53.45838, -113.43020 | ok | ok | ok | ok | **BAD** | 2026-12-28 | Roof and platform almost white. [photos](in-sim/review/P160.jpg) |
| P161 | Lewis Farms stop | 53.52276, -113.66698 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Most of the slab between the platforms is under the ground. [photos](in-sim/review/P161.jpg) |
| P162 | Aldergrove/Belmead stop | 53.52123, -113.64826 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab half under the ground, wavy edges; the south platform is cut into too. [photos](in-sim/review/P162.jpg) |
| P165 | Meadowlark stop | 53.52185, -113.59489 | ok | ok | ok | ok | ok | 2026-12-28 |  |
| P166 | Glenwood/Sherwood stop | 53.53095, -113.59030 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab edge jagged at the west end. [photos](in-sim/review/P166.jpg) |
| P167 | Jasper Place stop | 53.53982, -113.59033 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | South half of the slab is under the ground. [photos](in-sim/review/P167.jpg) |
| P168 | Stony Plain Road/149 Street stop | 53.54132, -113.58053 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Small holes in the slab at the west end. [photos](in-sim/review/P168.jpg) |
| P169 | Grovenor/142 Street stop | 53.54315, -113.56459 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Hole in the slab at the west end, jagged pieces east of the stop; roofs and slab almost white. [photos](in-sim/review/P169.jpg) |
| P170 | Glenora stop | 53.54650, -113.55033 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Most of the slab between the platforms is under the street. [photos](in-sim/review/P170.jpg) |
| P171 | 124 Street stop | 53.54698, -113.53681 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab at both ends; roofs almost white. [photos](in-sim/review/P171.jpg) |
| P172 | Brewery/120 Street stop | 53.54619, -113.52771 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged slab ends; roofs and slab almost white. [photos](in-sim/review/P172.jpg) |
| P173 | The Yards/116 Street stop | 53.54620, -113.52035 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | East half of the slab is under the ground; jagged edges. [photos](in-sim/review/P173.jpg) |
| P174 | MacEwan Arts/112 Street stop | 53.54621, -113.51479 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Jagged gaps in the slab. [photos](in-sim/review/P174.jpg) |
| P175 | NorQuest stop | 53.54525, -113.50486 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Slab missing between the platforms, loose triangles at both ends. [photos](in-sim/review/P175.jpg) |
| P176 | Alex Decoteau stop | 53.54305, -113.50199 | ok | ok | **BAD** | ok | **BAD** | 2026-12-28 | Small gap in the slab; roofs and slab almost white. [photos](in-sim/review/P176.jpg) |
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
