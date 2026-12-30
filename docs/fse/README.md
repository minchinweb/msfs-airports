# FSEconomy reference data

- `aircraft-configs.xml`: FSEconomy's aircraft configs data feed (408 aircraft), downloaded 2026-12-26. Tanks are in US gallons, weights in kg, `CruiseSpeed` in knots. `FuelType` 0 is 100LL, 1 is Jet A. `CruiseSpeed` is true airspeed.
- `aliases.xml`: FSEconomy's aircraft aliases feed (the sim aircraft titles FSE accepts for each model), downloaded 2026-12-26. A few entries have invalid characters, so XML parsers reject it: read it as text.
- `audit.md`: which MSFS 2024 planes match an FSE model, checked 2026-12-30.
- `alias-candidates.md`: aliases a later session could make.
