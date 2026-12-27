# CEV7 / Tofield: status

Project: `airport-cev7/airport-CEV7-tofield-ab.xml` (package `cardboardgt-airport-cev7-tofield`, v0.1.0). Build: `.\build.bat cev7` (sim closed; see CLAUDE.md build notes).

2026-12-27: moved out of the repo root, renamed from `minchinweb-`, and its paths fixed so that it builds. The thumbnail is the grey placeholder.

**The airport is still an empty shell:** `CEV7.xml` has a name and a marker, with no runway, taxiways or parking. Do not install or release it as it is: it adds nothing to the default airport, and its `magvar` of 0 would replace the real variation (about 13 degrees east, so negative in the XML).

The sim's default CEV7 (Little Navmap): runway 10/28, 3000 x 72 ft asphalt, 118.57 true, elevation 2,308 ft, nine parking spots.
