# CYED / Namao: status

Project: `airport-cyed/airport-CYED-namao.xml` (package `cardboardgt-airport-cyed-namao`, v0.1.0). Build: `.\build.bat cyed` (sim closed; see CLAUDE.md build notes).

Idea: ahistoric, like CYXD. Namao as if the runways had stayed open: the 14,000 ft runway of 1955-94, the 1940s hangars, the Cold War nose dock and the later hangar line with its tower, all at once.

## 2026-12-25: first version. Builds (exit 0); NOT yet seen in the sim

Everything is generated. Do not edit `CYED.xml` by hand, and do not save from the Scenery Editor (it drops the approaches, seen on H28).

    python -I airport-cyed/tools/gen_buildings.py       # palette and 7 building models
    py -3.15 -I airport-cyed/tools/gen_cyed.py          # CYED.xml (needs shapely)
    py -3.15 -I airport-cyed/tools/preview.py OUTDIR    # layout over the aerial, and the models, to check by eye

`cyed.py` holds the local frame (metres east/north of the sim's CYED marker) and the runways. The model writer is H28's `gen_port.Mesh`, imported. `preview.py` needs `docs/cyed/fetch_esri.py` run first.

### Check in the sim first
1. The north-west 1,200 m of 12/30, where the army has built since 1995: buildings, vehicles, trees and roads gone, no bumps, and the grass cover looks right. The aerial's roofs may show through beyond the grass.
2. Runways, taxiways and buildings line up with the sim's aerial. If not, shift `LAT0`/`LON0` in `cyed.py`.
3. The approaches, the NAMAO1 departure and the TACAN are listed and load. EB may show twice (the sim's and ours). The sim's cannot be excluded: `DeleteNavigation` removes NDBs worldwide and the SDK says never to publish it, and `DeleteAirport` only reaches an airport's own terminal NDBs, which EB is not. If it does show twice, comment ours out until the sim drops EB.
4. PAPI position: `biasZ` is measured from the runway's midpoint, as the SDK says; FSX measured from the end (open question from H28 too).
5. Hangar doors face the ramps, the tower is on the ramp side, the nose dock opens to the north-east.

## What is documented

| Item | Value used | Source |
|---|---|---|
| Runway 12/30 | 14,000 x 200 ft, 135.19 true | On Track 1978 (as 11-29); pavement on the Esri imagery measures 14,000 ft and 61.6 m |
| Runway 03/21 | 6,800 x 150 ft, 45.12 true | On Track 1978 (as 02-20); 1957 plan; imagery |
| Outlines past the ends of 02-20 and 11 | not runway: 450 ft wide and 1,000 ft long, cleared overrun | 1957 plan (labelled 6,800 x 150); imagery (03-overrun, 21-overrun): the concrete ends where ours does, with mown grass beyond 21 |
| Before the extension | 11-29 8,400 x 150 ft, 02-20 6,800 x 150 ft | 1957 plan, which has "14,000 x 200" pencilled over it |
| Elevation | 2,257 ft | current listing; 2,256 ft in 1978; LiDAR agrees |
| Tower | 118.0 | On Track 1978, and still Namao's frequency |
| Edmonton Terminal | 119.5 | current CYED listing |
| EB NDB "Namao" | 256 kHz, 53.668335 -113.460281 (the sim's exact position) | current navigation data. The sim still has it; ours is a safeguard in case it goes (William, 2026-12-25) |
| BQ NDB | 242 kHz, 6.8 NM, track 287 magnetic to the field | On Track 1978. Position computed from that at 23 E variation, so about +-0.3 NM |
| TACAN | UED, channel 87X (114.0 MHz), 53 40 43 N 113 27 39 W | Canada Flight Supplement, 20 Nov 2008, planning section: listed as decommissioned |
| PAR / quad radar (AN/TPN-501) | existed; cannot be made in the sim | C&E Museum page |
| Right-hand circuits | 21 and 30 | On Track 1978 (as 20 and 29) |
| High intensity lights, approach lights and VASIS on 12/30 | ALSF-1 and PAPI used | On Track 1978; types not given |
| Taxiways and letters | A to Q | On Track 1978 sketch, 1957 plan; C, D, F, K, J are hard to read, so some letters may be swapped |
| Midfield tower site | 1138, -312 | On Track sketch; its paved pad and access road are still there |

Runway numbers are 12/30 and 03/21, not 1978's 11/29 and 02/20: they match the sim's variation (13.7 E) and the later real numbers.

## What is invented
- **No Namao approach plate, departure or ILS frequency was found.** Fictional: ILS 12 (INM, 108.7) and ILS 30 (IED, 110.7), RNAV 12, 30, 03 and 21, NDB-A (circling on EB), the NAMAO1 departure (runway heading to 3,200 ft).
- **ILS headings fixed 2026-12-27.** Both localizers pointed 13.7 degrees off their runways: the `<Ils>` heading is magnetic, and ours was true. `ils_xml()` now writes 121.53 and 301.53 with `magvar="-13.66"`, the same fix as CYXD's ILS 34. Not measured in the sim since. See `docs/cyxd/STATUS.md`, 2026-12-27.
- **`<Approach heading>` is TRUE** (2026-12-27): all eight here were magnetic, 13.7 degrees off. The sim's own approaches at PANC, PAFA, PABE, KGEG and KBGR (no add-on installed) hold the true heading: 48 of 51 are within a degree of the runway, none near magnetic (SimConnect `FAF_HEADING`). Microsoft and Asobo airport packages (KSEA, KLAX, KJAC, KJFK, NZRO, NZGS, YBHI) agree: 92 of 112 true, none magnetic, as does the SDK's KBOS sample. The legs' `magneticCourse` and an `<Ils heading>` stay magnetic.
- Both ILSs stay (William, 2026-12-25). A back course for 12 off a runway 30 localizer would be plausible for the period, but no record of one was found.
- BQ also serves an NDB approach to Twin Island. It is in the CEE6 package with its own copy of BQ (keep the two the same). Tried here first, as an `<Airport ident="CEE6">` holding only the approach: the sim did not add the two packages up as the SDK docs say, but took this one for the whole airport, with no runways and no starts (sim, 2026-12-27).
- NDB 30 from BQ uses the documented beacon, distance and track; its altitudes are ours.
- Suggested minimums are in XML comments. No obstacle survey behind them beyond 1.3 km (LiDAR: nothing over 15 m above the runway ends there).
- **Rotating beacon:** a bare `<Beacon>` draws nothing (seen at CEF4), so since 2026-12-27 it hangs on the sim's `RotatingBeacon_Tower`, as in the SDK docs. Seen in the sim the same day: a white double flash about every 5 s at night.
- Ground 121.7, ATIS 128.35, windsocks, beacon, parking stands and the north-west dispersal ramp's exact shape.

## Buildings (previews: `models-preview.png`)
| Model | Basis |
|---|---|
| South hangar line and tower | 2011 photos, imagery, LiDAR heights. The best documented |
| Hangar 1 (93 x 126 m) | still stands: imagery and LiDAR height (16.4 m). Doors at both ends inferred from the 1957 plan; colours guessed |
| Hangars 2 and 3 (49 x 66 m) | gone. Outline from the 1957 plan (+-10 m); height, roof, doors and colours guessed. "Hangar 1, 2, 3" are our names |
| Nose dock | identified by size and place: a 40 x 20 m shed, 14.9 m to the ridge, facing the SAC ramp. Walls and doors guessed |
| Support building | imagery and LiDAR; walls guessed |
| EB aerial | still stands, 100 m north-west of the published position (which is in a hayfield). Mast, spokes and guys measured on the imagery, height from LiDAR (13.1 m). The signal stays at the sim's position |
| BQ aerial and hut | form assumed: a copy of EB's, on open grass 21 m from the computed position |
| Midfield tower | site known, form is a generic 1950s RCAF tower |

The rest of the base (army buildings south of taxiway C, Lancaster Park, the supply depot) is left to the sim.

## Ideas for later
- Approach plates: DND's GPH 200 or a Canada Air Pilot from the 1960s-90s would settle ILS and departures. Library and Archives Canada has aerial photos.
- An FS2004 scenery, "Namao, Canadian Armed forces CYED", is listed at https://www.freewarescenery.com/fs2004/canada.html (file on flightsim.com). Not downloaded; its AFCAD may have ILS data, and its readme may give sources.
- The compound by EB's aerial (53.6695, -113.4618) has a building with a 17 m lattice mast and two orange-and-white buildings; it is the midfield tower's site, so compare our assumed tower with it.
- Photos of Hangars 1 to 3, the midfield tower and the nose dock before 1994.
- Static C-130s, Chinooks or a Shuttle; fuel tanks; the ammunition dump north-east of the field.

Sources and links: `SOURCES.md`. Older Namao photos (1946 flying wing): `docs/cyxd/cyed-namao-photos/`.
