CYED Namao
==========

53°40′32″N, 113°27′47″W

![The hangar line and control tower](../docs/cyed/in-sim/header-hangar-line.jpg)

The former RCAF Station Namao, later CFB Edmonton, just north of Edmonton,
Alberta. Its main runway was 14,000 ft long and a Space Shuttle emergency
landing site. The airfield closed to aeroplanes in the 1990s, and the army has
since built on one end of the runway.

In Microsoft Flight Simulator 2024, this replaces the default helipads with
Namao as if it had stayed open. It mixes eras on purpose:

- runway 12/30 at its full 14,000 × 200 ft, and 03/21 at 6,800 × 150 ft, both
  on their real slopes
- taxiways and ramps from the 1957 plan and a 1978 pilot's guide, lettered as
  in the guide, with signs throughout
- the hangar line and control tower, with 408 Squadron's sign and the car park,
  the lost 1940s hangars and the Strategic
  Air Command nose dock
- stands for transports, heavies, light aircraft and helicopters
- the EB, BQ and XD beacons and the UED TACAN (channel 87X, 114.0)
- ILS 12 and 30, RNAV to all four runways, NDB 30, NDB 03 and circling NDB-A,
  and a departure. Apart from the BQ track these are made up: **not for real-world
  navigation**

Namao is a military base. In real life, it needs prior permission.

Chart
-----

[![CYED at a glance](../docs/cyed/rendered/CYED-glance.png)](../docs/cyed/rendered/CYED-aerodrome.png)

Click it for the [full aerodrome chart](../docs/cyed/rendered/CYED-aerodrome.png). Not for real-world
navigation.

Duplicated beacons
------------------

These beacons are defined in more than one place, so that each package works
without the others. The copies must match exactly. Only one package has the
beacon's model on the ground; the other copies are the radio signal alone.

| Beacon | Defined in | Used by |
|---|---|---|
| BQ, 242 kHz | CYED and CEE6 | CYED's NDB 30, CEE6's NDB-C |
| XD, 266 kHz | CYED and CYXD | CYED's NDB 03, CYXD's approaches |
| EB, 256 kHz | CYED and the simulator itself | CYED's NDB-A and missed approaches |

With the packages installed together, BQ, XD and EB each showed up only once in
the simulator (checked December 29, 2026).

If a duplicate ever causes problems, remove its `<Ndb>` from one of the
packages and rebuild it. For CYED, remove it from `tools/gen_cyed.py` and run
that again; for CEE6, from `tools/gen_cee6.py`; for CYXD, from `CYXD.xml`. That
package's approaches from the beacon then need the other package installed (for
EB, only the simulator).

Credits
-------

Building footprints © OpenStreetMap contributors (ODbL). Heights: Natural
Resources Canada LiDAR (Open Government Licence – Canada).

Release History
---------------

### v1.1.1 -- December 30, 2026

The BQ beacon moved about 170 m south, to the radio masts marked on a federal
topographic map with 1977 data. It now has two masts, a wire aerial and a hut
(their look is assumed), and NDB 30 follows it. Update CEE6 to 1.0.2 as well if
you use both.

### v1.1.0 -- December 29, 2026

New approach: NDB 03, from the XD beacon (266 kHz) just south-west of the field,
with a procedure turn. The beacon is included.

### v1.0.0 -- December 27, 2026

First public release.
