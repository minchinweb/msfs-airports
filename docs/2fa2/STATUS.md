# 2FA2 / Monroe Airpark: status

Project: `airport-2fa2/airport-2FA2-Monroe-Airpark.xml` (package `cardboardgt-airport-2fa2-belleview`). Build: `.\build.bat 2fa2` (sim closed; see CLAUDE.md build notes).

## 2026-12-27: moved out of the repo root, prepared for release as 1.0.0
- Was `minchinweb-airport-2fa2-belleview` 0.1.2, in the root. Version 0.1.2 was zipped in March 2025; no public release was found on GitHub, or by a web search of FlightSim.to.
- `magvar` was 353.73, which is 6.27 degrees EAST (the SDK: positive is west). Now 6.27. The stock value at Ocala (KOCF) is 6.18 west.
- `deleteAllStarts` is on. The stock airport's starts for 18 and 36 (about 170 m apart, just south of 09/27) were left behind, without a runway. No current listing has a north-south runway; old FAA records, charts and aerials were not checked.
- Checked against the FAA data in AirNav (effective 2026-12-24): one turf runway 9/27, 4000 x 65 ft, 500 ft displaced threshold on 27 only, 75 ft, private, unlighted windsock, no lights. No CTAF is published. OCF and INF weather frequencies as in the XML.

## Still to do
- See 1.0.0 in the sim: the four 09/27 and parking starts, no 18/36 starts, headings of about 096 and 276 magnetic on the runway.
- New pictures. The README header and the thumbnail are from March 2025, and the header shows the airport label.
- Tag `2fa2/v1.0.0`, GitHub release with the zip, FlightSim.to page.
