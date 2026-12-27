# ES-30 FSE variant: electric motors

## FIXED (2026-12-26, sim 1.9.37.0): our own motor module
Asobo's `motor_sim` WASM doesn't load for a preset outside its package, so nothing drove engines 2/3. The variant now has its own.
- Source: `aircraft-es30/Sources/motor_sim/motor_sim.cpp`. Compile with `build.bat` in that folder (SDK compiler only, no Visual Studio), then build the ES-30 package. Output: the preset's `wasm/es30_fse_motor_sim.wasm`, named in the preset's `systems.cfg` `[WASM_SYSTEM.0]`.
- What it does, per motor: circuit switch follows `L:1:XMLVAR_ES30_ELECTRICAL_ENGINE_MASTER_n`; `TURB ENG CORRECTED N1` = `TURB ENG COMMANDED N1`, or 0 without power; circuit power setting = `TURB ENG MAX TORQUE PERCENT`.
- That covers every variable named in Asobo's module except `THROTTLE LOWER LIMIT`, whose use there is unknown (reverse matches stock without it).
- If Asobo updates the ES-30's motors, we don't get it. Compare again with `test-tools/seq.py` and `seq2.py`.

Tested against stock (same runway, same script):
| | stock | ours |
|---|---|---|
| idle | 891 prop rpm, 0.18 %/min drain | 891, 0.18 |
| 60% | 1892, 2.2 %/min | 1892, 2.25 |
| full throttle, motor thrust | 5085 lb | 5236 lb (moving at slightly different speeds) |
| full reverse, motor thrust | -1111 lb | -1107 lb |
| master off (cover open) | N1 to 0 at once, prop stops within 20 s | same |

Then with the original settings restored (title `de Havilland Dash 8 100`, 2 x 420 gal, 30000 Ah): SimConnect reports 420 + 420 = 840 gal, idle drain 0.02 %/min (a tenth of stock), so the one-line `consumer.1` override works. Scripted takeoff at CYED and climb through 3,300 ft: motors within 1% of the turbines' thrust.

Not tested: cold and dark start, a long flight, a flat battery, the FSEconomy client.

## Aircraft selection panel
Source: SDK "Additional Aircraft Information". `Seats`, `Landing Surface`, `Cabin` and `Gear` are filled in by the Marketplace's package analyser and can't be set in a cfg. Settable: `ui_fuel_burn_rate`, `cruise_speed`, `ui_certified_ceiling`, `ui_max_range`, `ui_powerplant_specifics`, `ui_instrumentation`, `ui_additional_information`. The variant sets or inherits all of them.

## Cruise speed, measured (2026-12-26, about 39,000 lb, `test-tools/cruise.py`)
FSE speed is true airspeed. The ES-30 is meant to cruise on the electric motors with the turbines at idle.

| Altitude | Electric only, 100% | Electric only, 80% | All four engines, 60-70% | All four, limit |
|---|---|---|---|---|
| 10,000 ft | 238 KTAS, 50 gph, 21 %/h | 227, 50 gph, 17 %/h | 284, 127 gph (at the 245 KIAS limiter) | 287 (limiter) |
| 15,000 ft | 230, 48 gph, 18 %/h | 226, 48 gph, 16 %/h | 270, 96 gph | 308 (limiter) |
| 20,000 ft | 247, 42 gph, 15 %/h | | 288, 105 gph | 318 |

%/h is battery use with the 30,000 Ah battery used at the time, so about 5.5 hours electric (the stock battery would last about half an hour). Several runs hit the 240 s limit before settling fully, so read them as within a few knots. Limits: 205 KIAS normal, 250 KIAS red line.

## Which FSE aircraft to match (2026-12-26)
Speed has to match, then range. Size and weight can be fudged if it takes off with full fuel. Data: `docs/fse/`. The electric cruise is 225 to 250 KTAS.

| FSE aircraft | FSE speed | FSE range (gal / gph x kt) | Tanks |
|---|---|---|---|
| BAe Jetstream 41 (variant `es30_fse_js41`) | 240 | 1,054 nm | 2 x 439 |
| DHC-5 Buffalo (variant `es30_fse_dhc5`) | 240 | 938 nm | 2 x 420 |
| Dash 8 100/200 (variant `es30_fse_dh8a`) | 260, needs some turbine power | 1,092 nm | 2 x 420 |
| Dash 7 | 230 | 1,119 nm | 4 tanks, not built |
| Beechcraft 1900C / 1900D | 220 / 230 | 1,228 / 1,284 nm | 4 tanks, not built |

Dornier 328 (265 kt) and Embraer 120 (260 kt) are too fast. The stock ES-30's title, `ES30 Passengers`, is already an FSE alias for the Dash 8 100/200. The two new variants use the Dash 8 variant's motor module, so that folder has to stay.

Built and flown 2026-12-26 (package 0.3.0): both new variants load with the right title and tanks, and the shared motor module works. With full tanks and the default load (JS41 42,478 lb, Buffalo 42,224 lb; maximum is 41,000 lb) both lift off at about 126 KIAS after 25 to 29 s at full power from CYED runway 30. Fill the tanks with `test-tools/fill.py`.

## Battery size (2026-12-26)
Sized so electric-only cruise at 15,000 ft and full electric power lasts for FSE's range, with nothing left over: 700 Ah for takeoff and climb (21 nm), then 24.6 Ah/nm.

| Variant | FSE range | Battery |
|---|---|---|
| Dash 8 100/200 | 1,092 nm | 27,000 Ah |
| Jetstream 41 | 1,054 nm | 26,100 Ah |
| DHC-5 Buffalo | 938 nm | 23,300 Ah |

Measured in the Jetstream 41 with a 24,300 Ah battery: settled at 240 KTAS (FSE's own figure) and 24.3 %/h, twice, 4 minutes each; 97.2 % left at the top of the climb. The sizes above are scaled from that and were not flown again. The table under "Cruise speed" is from shorter runs that had not all settled: its 230 KTAS and 18 %/h at 15,000 ft are too low. Full range not flown; what the motors do on an empty battery is untested.

Variant pictures: cropped to 660 x 300 from Wikimedia Commons photos; credits and licences are in `ReleaseNotes.xml`.

---
Investigation notes (superseded where they differ from the above):

## ROOT CAUSE FOUND (2026-12-26, tested in the sim, 1.9.37.0)
Asobo's motor simulation WASM (`motor_sim`, `ES30_ElectricMotor_Simulation.wasm`) does not load for our preset. Without it nothing drives Engine.2/3, so they coast down.
- DevMode > Debug > Display WASM Debug Window, in flight: stock shows `Systems: 1`, our variant `Systems: 0`.
- SDK docs ("Creating WASM Systems", `systems.cfg` `[WASM_SYSTEM.N]`): a `systems.cfg` can only reference a WASM module in the same package. The module is in Asobo's package; our preset is in ours. (No refusal message was seen in the console; the link to this rule is inferred.)
- SimConnect logs, CEE6 runway 24, all configs at stock except `aircraft.cfg`: stock holds motor N1 at ~56% (891 prop rpm idle, ~1890 at 60% throttle). Ours falls from ~510 prop rpm to 0 within about 36 s, during the pre-flight taxi, and ignores the throttle.
- Circuits `ElecMotor1/2` stay on and the bus stays powered. The heavy batteries drain ~4%/min at idle (stock ~0.1%/min): the circuits draw full power when the WASM isn't managing them.
- `GENERAL ENG COMBUSTION:2/3` is 0 in stock too, and the `L:XMLVAR_ES30_ELECTRICAL_ENGINE_MASTER_n` values read 0 over SimConnect in both. Neither is a useful failure signal; use `PROP RPM:2/3` or `TURB ENG N1:2/3`.
- So the title, tanks and battery overrides are not the cause. The rebuilt `aircraft.cfg` does reach the sim (SimConnect TITLE = `ES30 FSE Test`); the menu shows `ui_variation`.

### Fix attempts (2026-12-26)
- Copying Asobo's module into our package does NOT work (tried, removed again). The `.wasm` in the VFS is a precompiled Windows DLL (`MZ` header), not WebAssembly. It registers (`Systems: 1`) but drives nothing: motors still stop, batteries still drain ~4%/min.
- Driving the motors from outside DOES work: `test-tools/drive.py` writes `TURB ENG CORRECTED N1:2/3` every sim frame over SimConnect. From a dead stop the motors reached 740 prop rpm at idle (still rising) and 1359 at 40% throttle, and spun down when it stopped.
- Next: write our own WASM system in our package (`[WASM_SYSTEM.0]` in the preset's `systems.cfg`; a module in our package does get registered). It must set corrected N1 for engines 2/3 from the throttle (stock idles at ~55.8% N1), respect the motor master switches and circuit state, and manage `ElecMotor1/2` circuit power so battery drain is realistic. Drain is not solved by `drive.py`. The SDK has the toolchain in `C:\MSFS 2024 SDK\WASM` (not tried yet).
- Then restore the title, the 2 x 420 gal tanks and the bigger battery, and test a takeoff at CYED.
- DevMode "Build All in project" works with the sim running, and the variant picks up changes without a sim restart (end the flight first).
- `test-tools/`: `eslog.py` (read-only CSV logger), `esctl.py` (send events), `drive.py` (stand-in motor driver).

---
Earlier notes (2026-10-10), partly superseded by the above:

## Problem
`cardboardgt-aircraft-es30-fse` / preset `es30_fse_dh8a` (title `de Havilland Dash 8 100`, kept so FSEconomy matches it).
The two electric motors (Engine.2/3, `ElecMotor1/2`) run, then spin down. The gas turbines are fine.
The stock Asobo `es30_passengers` variant works with all four engines.

## Goals (preset must provide)
1. FSE tanks 2 x 420 gal (stock is 2 x 215).
2. Bigger heavy battery ("superpowered": 30000 Ah vs stock 3000 Ah; stock is ~100 nm electric range).
3. Title must stay `de Havilland Dash 8 100` (FSEconomy matches on title; other match fields may be possible).

## Where the stock config lives (VFS, needs to be restarted after each game restart)
`...\LocalState\VFSProjection\simobjects\airplanes\asobo_es30\`
- Electrical: `attachments/asobo/function_interior/config/systems.cfg` (`[ELECTRICAL]`, 2 low + 6 heavy batteries, 800 V, ElecMotor circuits 16 MW each, buses/lines).
- Fuel + engines: `attachments/asobo/function_exterior/config/flight_model.cfg` `[FUEL_SYSTEM]` (Version=Latest, Tank.1/2, Engine.1-4 incl. LeftElecMotor/RightElecMotor, pumps, valves, lines).
- Motor sim: `attachments/.../function_exterior/wasm/es30_electricmotor_simulation.wasm` (`motor_sim`).
- The stock preset `presets/asobo/es30_passengers/config/*` is almost empty (`systems.cfg` and `flight_model.cfg` are only `[MODULAR_MERGE]`).

## Findings
- SDK merge rules: indexed entries (`consumer.1`, `Tank.1`, ...) from a preset are *appended*, not replaced; non-indexed keys are overridden. The original one-line `consumer.1` override therefore added a duplicate `ConsumerHeavyBattery`. A full-block copy duplicates everything (saw Engine1Bus at 27 MW vs 18 MW elsewhere).
  Source: https://docs.flightsimulator.com/msfs2024/retail/content-configuration/modular-simobjects/modular-simobject-merging/index.md
- Observed behaviour differed from the docs for `Tank.*`: a preset `[FUEL_SYSTEM]` with only two tanks *replaced* the base tanks (2 tanks listed, 420 gal each). Unexplained.
- Electrical debugger with the duplicated/30000 Ah setup: buses ~858 V, motors ON ~853 V, 18.1 MW each, 40 mOhm (= 800^2/16 MW; the circuit is a fixed resistor, so power = V^2/R). Not an overload.
- Motors still spin down with `systems.cfg` empty, `flight_model.cfg` empty, `flight_performance.cfg` stock and EFB battery showing 3000.
  => the electrical and fuel overrides are NOT (alone) the cause.
- Preset `aircraft.cfg` lacks the stock `[PILOT]` section; `attached_objects.cfg` differs only by a comment.

## Old working-tree state (2026-10-10; restored since)
- `systems.cfg`: everything commented out (step 1).
- `flight_model.cfg`: empty, so stock 2 x 215 gal tanks.
- `flight_performance.cfg`: copy of stock (original had `fuel_capacity = 840` and no `[PERFORMANCE_DATA]`).
- `aircraft.cfg`: title changed to `"ES30 FSE Test"` as a bisect test. Originals are in git HEAD.
- Copies of every earlier variant: `docs/es30/test-variants/` (`*.bak`, plus the step-1 full-block file).

## Open question from the last test
After rebuilding with the new title, the sim (even after a restart) still showed the OLD variant name. Either the rebuilt `aircraft.cfg` isn't being picked up, or the displayed name comes from `ui_variation` rather than `title`.
The title test is therefore **inconclusive**. Check this first next time (compare the VFS copy of the preset's `aircraft.cfg` with the repo file after a rebuild).

## Next steps
1. Confirm the `aircraft.cfg` change reaches the VFS (name shown comes from `ui_variation`; consider changing that too, or check the VFS file directly).
2. If the motors still die with everything at stock except aircraft.cfg, test other `aircraft.cfg` differences (add `[PILOT]`, strip `ui_*`), then consider that the cause is outside the preset (other Community packages, package order, the loaded livery, the 0.2.0 edition package).
3. Also test the original title with an otherwise-stock preset to see if the title matters at all.
4. Once the motors work: restore the title, then re-add 420 gal tanks (start with `flight_model.cfg` full `[FUEL_SYSTEM]` block, 420 capacities, then see if motors survive) and add battery capacity with extra uniquely named `battery.*`/`consumer.*`/`supplier.*` entries + lines to `HeavyBatBus1/2`.
5. Dev Mode: Electrical Debugger and console for errors (no useful logs on disk: only `AsoboReport-RunningSession.txt`).
