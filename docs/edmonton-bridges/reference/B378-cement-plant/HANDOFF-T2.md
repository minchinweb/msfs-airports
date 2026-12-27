# B378 Cement Plant: handoff

Modelled 2026-12-26: `scenery-edmonton-bridges/tools/site_b378.py`. Model `br_b378_cement_plant`, placed at 53.5800, -113.6010, datum 680.30 m. Three LODs, the last 950 vertices. **Not compiled yet** (the sim was running) and **not seen in the sim**.

**Sourced:** the plan and height of each part, from the 2018 LiDAR.

**Assumed:** colours, roof pitch, gallery depth, trestles, stack taper, and the framing pattern on the preheater tower. The tower, stacks and west silo block follow a 2014 street-level photo; the other parts are plain masses. Pipework and small equipment are left out. No lights.

## Sim checks for William

- Whether the sim already draws the plant. The exclusion polygons clear generic buildings under the model only, so offices and small sheds should stay.
- The colours: pale grey sheeting and light concrete.

## Rebuilding

`python -I scenery-edmonton-bridges/tools/gen_bridges.py b378`. To resample the LiDAR, run `docs/edmonton-bridges/fetch-site-data.py B378` and then `python scenery-edmonton-bridges/tools/site_b378.py --sample`.
