# Z424 Baseline Road over CN: modeling brief

Z424 Baseline Road over CN: Baseline Road over the CN line and Railway Street (Alberta 77288-1, 1979) and over the refinery siding (78595-1, 1979)

Sourced (docs/edmonton-bridges/reference/Z424-baseline-road-cn NOTES.md, geometry.json):
  * plan: OSM; deck edges: 2018 LiDAR; levels read off it by hand (vehicles and power lines spoil the fit)
  * Alberta Structure-Export.csv: 28.0 + 28.0 + 11.9 m, and one span of 38.0 m; concrete piers
  * Google Street View, November 2020 and June 2026: pale concrete girders, wide concrete wall piers, two-rail railing, raised median with lamps
Assumed (flagged): girder count and depth, abutment stations within about 2 m.

Modelled 2026-12-27, see `HANDOFF-T2.md`. The Alberta records near the site are in `geometry.json`, `alberta_structures`.
