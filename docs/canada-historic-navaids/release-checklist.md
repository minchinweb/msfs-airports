# Canada historic navaids: release checklist

Written 2026-12-30, against package 0.1.0 (February 2026). It has had no release.

## Finish the package

- [ ] Check these frequencies against a chart or the Canada Flight Supplement. Different beacons share one in our file,
  which may be right or may be a copying slip: 2S and 3M (406), 3Z and 4O (388), 7J and D6 (261), OJ and QL (239),
  YC and YOP (344), 7V, ZCA and ZU (233)
- [ ] Check which of them the sim has already, so that none exists twice
- [ ] Tune a few in the sim: one NDB, one DME, and the YBW VOR
- [ ] Decide if it stays signals only, or gets masts and huts
- [ ] Thumbnail: still the grey "Placeholder"
- [ ] Release note 0.1.0: "Dryaton" and "Calagary" are misspelled
- [ ] Readme: finish the draft

## Release

- [ ] Version 1.0.0 in the package definition and `ReleaseNotes.xml`; build; check that `manifest.json` has it
- [ ] Zip with Build & Export (Community publishing) and load it from the zip
- [ ] Tag and GitHub release (William's yes first)
- [ ] FlightSim.to page: promo pictures need a map or an instrument, as there is nothing to see outside
