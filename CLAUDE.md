# msfs-airports

MSFS 2024 add-on projects: airports and FSE aircraft variants. The sim is the **MS Store** version. Each project folder has its own project XML, e.g. `airport-cyxd/airport-CYXD-edmonton-blatchford-field.xml` or `aircraft-es30/airplane-es30-fse.xml`. Each project's handoff notes are in `docs/<project>/STATUS.md` (or `status.md`). Read the relevant one before resuming work.

## Commits

Prefix commit messages with 🤖.

## 3D models: LODs, draw distance, stock objects

Every scenery model we generate needs a last LOD under 1,000 vertices, or MSFS 2024 holds it back until it is large on screen (B262 popped in at 0.5 nm). `bridgelib.save_chunks` (bridges) adds them automatically, and so does `tools/model_lods.add_lods`, which CYXD's `gen_buildings.Mesh.save` and every H28 `gen_*.py` call after each save; call it from any new model writer too (after any later rewrite of the glTF). Never let two overlapping faces share a plane (they z-fight). Scale stock trees to their real height: their own sizes are 18 to 62 m. The details, the vertex-count table and how to read a stock object's size are in `docs/edmonton-bridges/MODEL-NOTES.md`, "Standard practice: LODs and draw distance". These apply to the airport packages too.

## MSFS SDK docs MCP server

The `msfs-sdk` MCP server searches the MSFS SDK documentation (our fork https://github.com/minchinweb/MSFS-SDK-MCP, branch `retail-docs-site`; it reads the docs site's new layout, which the original `msfs2024` branch can't). It is registered in local scope (`~/.claude.json`, not committed), so install it on every new computer. It needs Node 18+. If `msfs-sdk` is missing from `/mcp`, offer to run these steps:

    cd D:\Code
    git clone -b retail-docs-site https://github.com/minchinweb/MSFS-SDK-MCP
    cd MSFS-SDK-MCP; npm install; npm run build
    # then, in this repo's folder and in ../msfs-airports:
    claude mcp add --scope local msfs-sdk -- node D:/Code/MSFS-SDK-MCP/dist/index.js

Adjust the path if the clone is elsewhere. Check with `claude mcp list`. The tools only load in a new session. The fork has no `bin` or `prepare` script, so `npx` from GitHub does not work.

## Reading the sim's default airport data

MSFS 2024 cannot export a default airport to editable XML, and ADE is 2020-only. Use `python -I tools/sim_airport.py <IDENT> [...] [--sim msfs] [--json out.json]` instead. It reads Little Navmap's database (which Little Navmap builds from the sim through SimConnect) and prints the marker, runways and ends, starts, parking, taxi paths, frequencies and approaches. It prints the date Little Navmap last loaded the scenery library first; if that's old, ask the user to run Scenery Library > Load Scenery Library in Little Navmap.

## SDK procedure reference

`docs/sdk-reference/KBOS Procedures.xml` is the SDK's procedure reference: approach XML in the `<Approach>`/`<Leg>` format, with `<Transition>`, `<Waypoint>` and `<Ndb>` entries. It is a fragment with no root element, so wrap it before parsing. It covers approaches only, with no departures or arrivals. Use it for the XML shape of approach, landing and procedure entries. Do not copy its fixes or idents into another airport.

## Building

Use `build.bat` in the repo root. From the bash tool, run it through cmd. The `//c` stops Git Bash from rewriting `/c` as a path:

    cmd.exe //c build.bat cyxd             # airport-cyxd
    cmd.exe //c build.bat es30 -rebuild    # full rebuild of aircraft-es30
    cmd.exe //c build.bat 2fa2             # airport-2fa2
    cmd.exe //c build.bat bridges          # scenery-edmonton-bridges
    cmd.exe //c build.bat calgary          # scenery-bridges-calgary (also: red-deer, lethbridge, grande-prairie, alberta)
    cmd.exe //c build.bat buildings        # scenery-edmonton-buildings
    cmd.exe //c build.bat fse-aliases      # aircraft-fse-aliases

- The project can be a short name (`cyxd`, `es30`, `navaids`), a project folder, or a project .xml. Run `build.bat -h` for all options.
- Exit codes: 0 built with no errors, 1 built with errors, 2 nothing built or not confirmed, 3 setup problem.
- The script judges the result from `<project>/_PackageInt/_RPTErrors.xml`, which is rewritten at the end of every build. It prints the error messages and saves them, with the rest of the run, to `_build/last-build.txt`. Read that file rather than asking the user to copy console output.
- With the sim closed, it uses the SDK's `fspackagetool.exe` (the documented route). The SDK path comes from `MSFS2024_SDK`, or else `C:\MSFS 2024 SDK`.
- With the sim running, it is unverified. The script tries `fspackagetool` first. If nothing happens, it calls `FlightSimulator2024.exe -I ";" BuildAssetPackages ...` directly (syntax from MSFS 2020). If both give exit code 2, ask the user to build from DevMode > Project Editor, or to close the sim and rerun.
- Running `fspackagetool` directly from the agent shell once exited immediately with "Attached to EXE". If `build.bat` reports no build, retry with `-window`, which runs the builder in its own console window.
- A rebuild does not reload scenery in a running sim. The user has to restart the sim to see changes.
- Once a method is confirmed to work or fail, note it here (sim open or closed, with or without `-window`) so the next session doesn't re-test it.

## Confirmed build notes (2026-10-10, sim closed)
- `MSFS2024_SDK` in the user's environment points to `D:\MSFS\MSFS 2024 SDK\`, which has no `Tools\bin\fspackagetool.exe`. The SDK is at `C:\MSFS 2024 SDK`. Override per run: `$env:MSFS2024_SDK='C:\MSFS 2024 SDK'`.
- Run it from PowerShell: `cmd /c ".\build.bat cyxd"`. From Git Bash the GNU `find` shadows Windows `find` and the sim-running check fails. `cmd /c build.bat` without `.\` also fails.
- With the sim closed, `fspackagetool` built CYXD (exit code 0, `_RPTErrors.xml` empty, BGL rewritten) without `-window`. It prints "Attached to EXE" and a odd exit code (-2015035325); ignore it, `build.bat` judges by `_RPTErrors.xml`. On the MS Store sim it may pop up "Something went wrong launching your game. Custom arguments were used." The build still completed; just dismiss it.
- After a successful build `fspackagetool.exe` can stay alive (the build is already complete: `_RPTErrors.xml` is empty and `Packages/.../layout.json` is fresh) and keep `build.bat` from returning. Check those two files, then kill the process (`Stop-Process -Name fspackagetool`). Seen 2026-10-12.
- Seen 2026-10-14 (sim closed, fresh worktree): `cmd /c "cd /d <repo> && .\build.bat cyxd -window"` built OK (exit 0) and takes about 30 s. A leftover "Microsoft Flight Simulator 2024" launch dialog from a previous build (processes `gamingservicesui`, `gamelaunchhelper`) makes the next run report "NO BUILD" until it is closed. Run one build at a time, and kill `fspackagetool` when done. `_RPTErrors.xml` showing only `CompileMemory failed` is a real compile failure (it was a bad `<Departure>`).
- `fspackagetool.exe` stays running after the package is written, and it exits with a nonzero code (`-2015035325`) even when the build is good. Windows Terminal is the default console host and leaves that tab open (seen 2026-10-14; the user had to close it). `build.bat` starts the tool under `cmd /c "... & exit /b 0"`, waits until `_RPTErrors.xml` is rewritten, allows up to 12 s for `layout.json`, then `taskkill /IM fspackagetool.exe /F`. The wrapper exits 0 and the tab closes. Do not leave a build window for the user to close.
- 2026-10-14: the MS Store sim has a pending update. `fspackagetool` still compiled `scenery-edmonton-bridges` with the sim closed (`_RPTErrors.xml` empty). Do not launch the sim from a build until William has updated it in the Xbox app. The packager may still pop the "Custom arguments were used" / update dialog; dismiss it. The build does not need the sim.
- 2026-10-14, `scenery-edmonton-bridges` with a `ModelLib` group (sim closed, PowerShell, `.uild.bat bridges -window`, `MSFS2024_SDK` overridden): builds OK (exit 0), but every second run says "NO BUILD" until the leftover launch-dialog processes are killed (`Stop-Process -Name gamingservicesui,gamelaunchhelper,fspackagetool -Force`). Do that before each build. `fspackagetool` had not written `Packages/.../layout.json` when `build.bat` closed it, so run `python -I scenery-edmonton-bridges/tools/make_layout.py` afterwards.
- 2026-10-17, `scenery-edmonton-bridges-poi` (sim closed, PowerShell, `.\build.bat scenery-edmonton-bridges-poi -window`, SDK overridden): built OK (`_RPTErrors.xml` empty, BGL and `layout.json` written) but the builder's Windows Terminal tab stayed open because `fspackagetool` was still alive. Do not use `-window` from the agent; if the tab is left, `Stop-Process -Name fspackagetool,gamingservicesui,gamelaunchhelper -Force` closes it.
- 2026-10-21, sim RUNNING: `.\build.bat cyxd` (PowerShell, SDK overridden) gave "NO BUILD" (exit 2): `fspackagetool` produced no activity and the direct `FlightSimulator2024.exe -I ... BuildAssetPackages` call exited 0 with nothing written. Building with the sim open does not work; close the sim first.
- 2026-11-07, H28 (sim closed, PowerShell, SDK overridden): `try { Stop-Process -Name gamingservicesui,gamelaunchhelper,fspackagetool -Force -ErrorAction Stop } catch {}` killed nothing when `fspackagetool` wasn't running (the error stops the cmdlet, and the catch hides it). Builds kept saying "NO BUILD" until the leftover `gamingservicesui` and `gamelaunchhelper` were stopped one name at a time. Kill each name in its own `try`.
- 2026-11-02, CYXD (sim closed): a `<CarParking>` with `carsHeading` (or `isRectangle`) fails with `BGLCompiler | CompileMemory failed`, although `bglcomp.xsd` allows both. A bare `<CarParking>` with `<Vertex>` children builds. The sim then lines the cars up with the polygon's longest edge.
- 2026-11-02, CYXD (sim closed): a glTF material with `emissiveFactor` and the `ASOBO_material_day_night_switch` extension (`{"enabled": true}`, listed in `extensionsUsed`) builds without errors (the control tower's night-lit windows).
- 2026-11-03, CYXD (sim closed): two builds in a row said "NO BUILD" although `gamingservicesui` and `gamelaunchhelper` had been "killed" with the one-line `try { Stop-Process -Name gamingservicesui,gamelaunchhelper,fspackagetool -Force -ErrorAction Stop } catch {}`; both were still running afterwards. That form stops at its first error, so stop each name separately: `foreach ($n in 'gamingservicesui','gamelaunchhelper','fspackagetool') { try { Stop-Process -Name $n -Force -ErrorAction Stop } catch {} }`. The next build then went through (exit 0).
- 2026-11-16, H28 (sim closed, PowerShell, SDK overridden, no `-window`): built OK (exit 0) after stopping the three leftover processes one name at a time. A build run after changing only `ReleaseNotes.xml` left `manifest.json` untouched; the next run (`-rebuild`) rewrote it. After a release-notes or version change, check that `manifest.json` carries it.
- 2026-11-23, bridges (sim closed after a session, PowerShell, SDK overridden): every build said "NO BUILD". Run directly, `fspackagetool` prints only "Attached to EXE - waiting for completion" and exits 0 without launching the sim (no `gamelaunchhelper`). Not fixed by stopping the leftover launch processes, by `-window`, or by closing the background Xbox app (`XboxPcAppFT`). The XML was well-formed. Unresolved; the next things to try are launching the sim once from the Xbox app (a pending update may block headless launches), restarting the Gaming Services service (admin), or rebooting. Later the same day (H30 added; sim closed, PowerShell, SDK overridden, leftover processes stopped one name at a time, no `-window`): still NO BUILD. William then restarted the Gaming Services service, and the next `.uild.bat bridges` from PowerShell built OK (exit 0, `modelLib.BGL` and `layout.json` rewritten). When `fspackagetool` only prints "Attached to EXE" and builds nothing, restart Gaming Services first.
- 2026-12-14, bridges (sim closed, PowerShell, SDK overridden, no `-window`): the first run said "NO BUILD" (exit 2), but it had written both BGLs, and `modelLib.BGL` held the new model. It left `gamingservicesui` and `gamelaunchhelper` running. After those were stopped, the second run gave exit 0. When a run says NO BUILD, check the BGL timestamps before assuming nothing was built.
- 2026-12-22, bridges (sim closed, PowerShell, SDK overridden): every build said "NO BUILD". The leftover `gamingservicesui` window read "We couldn't sign you in to XBOX Live (0x80004005)", and `fspackagetool` waits behind it. Stopping the leftovers does not help; William has to get the Xbox sign-in working first. To see why a launch is stuck, read that window's text with UI Automation (`AutomationElement.FromHandle` on the process's `MainWindowHandle`).
- 2026-12-23, bridges and POI (sim closed, PowerShell, SDK overridden): the Xbox sign-in works again and both built OK (exit 0). The 2026-12-22 runs that said "NO BUILD" had written the BGLs after all. Building POI straight after bridges gave NO BUILD until the `gamingservicesui` and `gamelaunchhelper` left by the first build were stopped. BGL timestamps can be older than the build that wrote them, so check the file size or look for the model GUID.
- 2026-12-24, CEE6 (sim closed, PowerShell, SDK overridden, no `-window`): the first package here with a `MaterialLib` asset group (a ground material plus `Textures/*.png` and `.png.FLAGS`) built OK on the first run (exit 0). `fspackagetool` adds the `Context="Ground surface"` attribute itself.
- 2026-12-24, bridges from a new worktree, `D:\Code\msfs-airports-henday-east` (sim closed, PowerShell, SDK overridden, no `-window`): built OK (exit 0) on the first run, about 1 minute. It left `gamingservicesui` and `gamelaunchhelper` running.
- 2026-12-26, ES-30, sim RUNNING: DevMode > Editors > Project Editor > "Build All in project" builds OK with the sim open (3 builds). End the flight first; the next flight uses the new files, with no sim restart (aircraft only, scenery not tried).
- 2026-12-27, bridges and POI from the worktree `D:\Code\msfs-airports-whitemud` (sim closed, SDK overridden, no `-window`): both built OK on the first run (exit 0; bridges 38 s, 214 models). The `gamingservicesui` and `gamelaunchhelper` left by the first build were stopped before the second.
- 2026-12-27, CYXD, CEE6 and ES-30 one after another (sim closed, PowerShell, SDK overridden, `-rebuild`, no `-window`): all built OK (exit 0) with the three leftover processes stopped one name at a time before each build.
- An `<Ils>` `heading` is magnetic (true heading plus the `magvar` attribute as written). A true heading puts the localizer off the runway by the variation. Measured in the sim 2026-12-27.
- 2026-12-27, all 13 projects one after another from `D:\Code\msfs-airports` (sim closed, PowerShell, SDK overridden, `-rebuild`, no `-window`, leftover processes stopped one name at a time before each build): 12 built OK on the first run, 23 to 36 s each. The 2FA2 package came out without `layout.json` twice, although `build.bat` gave exit 0; it was written by hand in the format of `make_layout.py`. CEV7 failed (exit 1) on wrong paths. Later that day both moved from the repo root to `airport-2fa2/` and `airport-cev7/`, and both then built OK (exit 0, `layout.json` present).
- 2026-12-27, CEF4 from its new worktree `D:\Code\msfs-airports-cef4` (sim closed, PowerShell, SDK overridden, `-rebuild`, no `-window`): built OK (exit 0, `layout.json` present) on the first run.

- 2026-12-29, bridges, Calgary, Red Deer, Alberta and buildings one after another (sim closed, PowerShell, SDK overridden, no `-window`, the three leftover processes stopped one name at a time before each build): built OK (exit 0) on the first run several times. Once every build said "NO BUILD": the `gamingservicesui` window read "Syncing data...", because Xbox synced the cloud saves on every launch, for about 17 s. `build.bat` gives up when it sees no activity for 15 s (`IDLE`), and stopping the window makes the next launch start the sync over. Starting `fspackagetool.exe <project.xml> -nopause` and waiting longer for `_RPTErrors.xml` built all of them, 35 to 70 s each.
- 2026-12-29, buildings: `CompileMemory failed` can also come from one model. The `.gltf` missing from `_PackageInt/_tempFiles/<package>/<modellib>/<model>/` is the one that failed; the BGLs that compiled are still written, but `layout.json` is not, so the sim then loads nothing from the package.
- 2026-12-30, aircraft-fse-aliases (17 `ModularSimObject` groups in one package; sim closed, PowerShell, SDK overridden, no `-window`): built OK (exit 0) three times. The first build left out `layout.json`, and the next two wrote it. The builder drops a preset's `checklist` and `input` folders unless their files are listed under `<Extras>`.
- 2026-12-30: `SimConnect_FlightLoad` with a full `.FLT` (its `Sim=` changed) loads any plane as the user's, from the title screen or a flight, with no clicks. The engine runs, but the plane stays fixed in place, so it can't fly from there. AI-spawning a title and reading its tank SimVars works too (`aircraft-fse-aliases/tools/check_aliases.py`).

## Making a release zip
- Use DevMode > File > Open project, then Project > Build & Export > Community publishing. It rebuilds the package, validates it and writes `<package>.zip` to `Community\` in the export folder. Don't change the zip's contents afterwards (SDK); renaming it to `<package>-vX.Y.Z.zip` is fine.
- It works from the title screen, with no flight loaded (2026-12-27, H28 and 2FA2). The menu entry worked when the "Build & export" button did not. The contents match a `build.bat` build apart from a few stamp bytes. `fspackagetool` has no Community export, only `-marketplace`.
- Tag `<airport>/vX.Y.Z` and attach the zip to the GitHub release.
