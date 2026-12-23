# Y66 184 Street over CN at 118 Avenue: Tier 2 handoff

Modelled 2026-12-22: `scenery-edmonton-bridges/tools/site_y66.py`, a configuration for `tools/interchange.py`. Model `br_y66_184_street_cn`, placed at 53.5699, -113.6401 with datum 682.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 85131-1 (B294, 2004): 184 Street over the two CN main tracks, 230 m south of Y65. One skewed span carries both roadways and the path on the west side. The approaches run 150 m south and 60 m north; Y65's south approach starts beyond that. The tracks are left to the sim.

## Sourced

- **Plan:** OSM. Deck edges are from the 2018 LiDAR; the abutment lines, parallel to the tracks, are from the City 2019 aerial.
- **Span:** Alberta gives 18 m and a 26 degree skew. Taken as 18 m square to the tracks, that is 20 m along the road, which fits the abutments on the aerial.
- **Heights:** 2018 LiDAR (`elevation/y66-samples.json`). Deck at about 691.2 m, tracks at about 682.7 m.
- **Width:** 32 m gross (Alberta), matched by the LiDAR edges. The embankment's 3:1 slope is also from the LiDAR.

## Assumed

- Drawn as two road decks and a path deck side by side. The path takes its level from the southbound deck, because the LiDAR returns on its line come from the railing.
- Concrete girders 1.0 m deep. That clears the tracks by about 7.2 m; no clearance is published.
- The concrete wing walls at the four corners are left out.

The generator's report gives a smaller clearance for the road decks. It reads the bare-earth model, which is interpolated under a deck this wide.

## To check in the sim

1. The embankment against the sim's terrain, most of all at the four corners by the tracks.
2. The join with Y65's south approach near 118 Avenue.
