# LRT portals and underpasses (U397 to U406): sources

The pictures are not in git. They are reference only, in each folder's `streetview/`.

| What | Source | Where |
| --- | --- | --- |
| Street View captures (`U*.png`, `c*.png`) | Google Street View, mostly 2025, taken 2026-12-27 through the public map embed. © Google. Do not redistribute. | every folder but U401 (no street imagery) |
| `city-2021-gate.jpg` | City of Edmonton, https://transforming.edmonton.ca/wp-content/uploads/2021/12/Picture5.jpg | U397 |
| `city-2021-track-slab.jpg` | City of Edmonton, https://transforming.edmonton.ca/wp-content/uploads/2021/12/Picture15.jpg | U397 |
| `aerial/ortho-2019.jpg` | City of Edmonton 2019 orthophoto (`fetch-site-data.py`) | all |
| `elevation/*.tif` | 2018 LiDAR, 1 m (`fetch-site-data.py`) | all |
| Ground every 5 m along the tracks, crossings, platforms | 2018 LiDAR and OpenStreetMap, `../lrt-ground.json` | all lines |

## Least certain

- **U398 and R310:** the depth of this portal comes from R310's rail level, which is an assumption. The 2018 ground at the north end of the bridge's path is 627.7 m and the model's path is at about 625.6 m, so the north end of the bridge may be about 2 m too low.
- **U397:** heights are scaled from photographs (0.3 m). The track's slope inside the box is assumed.
- **U403:** the ground on the north side of the trench is estimated. The survey samples there fell inside the trench.
- **U405:** the survey read the struts as ground, so the floor under them is carried on at the grade of the visible part.
- **Terrain:** each trench depends on flatten polygons in 10 m steps. Whether the sim cuts the ground cleanly between the walls can only be seen there.
