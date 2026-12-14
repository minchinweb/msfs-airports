# L113 Highway 14 / Highway 21: Tier 2 handoff

Built 2026-12-14: `scenery-edmonton-bridges/tools/site_l113.py`, a configuration for `tools/interchange.py`. Model `br_l113_highway_14_highway_21` (about 3,600 polygons, 1 chunk, automatic LODs), placed at 53.4468, -113.2461 with datum altitude 740.00 m. The package builds (exit 0). **Not seen in the sim.**

## What is modelled

Alberta 77126-1 (1972) carries Highway 21 over Highway 14 (Poundmaker Trail) and two loop ramps. It is one deck with two FC (precast prestressed concrete girder) spans of 36.6 m on a solid wall pier in the Highway 14 median. OpenStreetMap maps it as two one-way lines 9.2 m apart, so it is drawn as two halves that meet at the structure's centre line:

| Half | Carries | Width | Lateral extent from its OSM line |
| --- | --- | --- | --- |
| NB | northbound, OSM 32834350 | 11.75 m | `t` -8.32 to 3.43 |
| SB | southbound, 32834764 | 11.75 m | `t` -5.98 to 5.77 |

Both Highway 21 carriageways run on 4:1 embankments for 400 m beyond each abutment. Highway 14 and the loop ramps are left to the sim.

## Sourced

- **Plan:** OSM.
- **Structure:** spans, 23.5 m gross deck, 20.1 m clear roadway, solid pier, tube rail and the clearances from the Alberta export and the 2013 inspection form (`NOTES.md`). The centre concrete median is from the Strathcona County 2026 work list.
- **Width and centre:** the 2018 first returns show one deck about 24 m wide, centred 0.8 m east of the midpoint of the two OSM lines. The two halves are placed to match: their outer edges are at 14.2 m west and 9.4 m east of the frame centre.
- **Heights:** 2018 LiDAR (`elevation/l113-samples.json`).
  - Deck top fits (model / DSM median): NB 753.58 / 753.61, SB 753.56 / 753.58.
  - Deck top above the road under it: 7.08 m (Highway 14 EB) and 7.12 m (WB).
- **Girder depth (derived):** 1.1 m, so that the slab (0.3 m), the girders and the flange are 1.52 m in all. That is the deck height above the road less the measured minimum clearances (5.58 m EB, 5.48 m WB). Modelled soffit clearance: 5.56 m over EB, 5.60 m over WB, 5.44 m over the north loop ramp, against a measured minimum of 5.42 m. The engine's span-based 1.83 m would have put the soffit at 4.8 m.
- **Pier station:** `interchange._solve` puts the pier at n -2.5 m, where the 2018 first returns put the structure's centre. No `shift` is needed. The pier clears both Highway 14 carriageways by 6.9 m.

## Assumed (flagged)

- **Girders:** 7 per half instead of Alberta's 28. Adjacent FC girders would overlap at this scale.
- **Median barrier:** 1.0 m, drawn as the two halves' 0.5 m inner parapets. Its width is not published.
- **Wall pier:** 1.2 m thick at the base, 2.6 m under the girders, flaring over the top 2.4 m, from 0.8 m inside each fascia. Judged from the Mapillary frames; not scaled.
- **Approaches:** 9.0 m per direction, the export's approach roadway width. They do not widen to meet the deck halves, because centred on their lines they would overlap each other. At each abutment, about 3.8 m of the east edge and 1.5 m of the west edge have no approach behind them.
- **No lamps** on the deck.

## Engine changes (`interchange.py`)

All are opt-in deck or site keys. Y76, Y77 and H54 regenerate byte-identical.

- `t`: a deck's lateral extent off its OSM line.
- `wap`: the approach width at the abutment.
- `carriage`: the carriageway width on the deck.
- `wall`: a solid wall pier instead of columns.
- `DSM_NEAR` (site): how far from an abutment the road profile may use first returns. The default is 25 m. L113 uses 15 m: at 25 m the first returns caught traffic on the south approaches and put 5 m and 11 m spikes into the road.

## Sim checks for William

- The deck against the sim's own Highway 21, and both halves meeting at the median without a gap.
- Highway 14 clear underneath, with the pier in the median, and the loop ramps clear.
- The ends of the approach embankments, and the abutment corners that stand wider than the approaches.
- The deck was struck in July 2025 and is under repair in 2026 (`NOTES.md`). The model is the 1972 form.

## Rebuilding

`python -I -c "import sys; sys.path.insert(0, 'scenery-edmonton-bridges/tools'); import site_l113; site_l113.sample()"`, then `python -I scenery-edmonton-bridges/tools/gen_bridges.py l113`. These need the venv with numpy and rasterio. The LiDAR clips are gitignored (`fetch-site-data.py L113`).
