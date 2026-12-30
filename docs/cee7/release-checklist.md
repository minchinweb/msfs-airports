# CEE7 Cooking Lake Seaplane Base: release checklist

Written 2026-12-30, against package 0.1.2 (November 2025). It has had no release.

## Finish the package

- [x] The docks sit on the water and reach the shore (seen in the sim 2026-12-30; pictures in `in-sim/listing/`)
- [ ] The four stands start afloat, clear of the docks
- [ ] Decide if the bare docks are enough, or if it should have the base's buildings
- [ ] Check the magnetic variation and the runway headings (07/25 is drawn at 90 true, 10/28 at 116 true)
- [ ] Check that the traffic frequency, 123.35, isn't read as a control tower (it is set as type TOWER)
- [ ] Give the thumbnail a summer picture; today's shows the lake in winter
- [ ] Delete the old `minchinweb-...` build in `airport-cee7/Packages/`, once William agrees
- [ ] Readme: finish the draft

## Release

- [ ] Version 1.0.0 in the package definition and `ReleaseNotes.xml`; build; check that `manifest.json` has it
- [ ] Zip with Build & Export (Community publishing) and load it from the zip
- [ ] Tag `cee7/v1.0.0` and the GitHub release (William's yes first)
- [ ] FlightSim.to page, as for the other airports
