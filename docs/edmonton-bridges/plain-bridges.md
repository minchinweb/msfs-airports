# Plain bridges: everything within 75 km, and Highway 2 to Calgary

Written 2026-12-28. 270 bridges, codes Z509 to Z779 (no Z757), all built by `tools/plainbridge.py` from the table `tools/plain_bridges.json`. **Not compiled, not seen in the sim.** The next free number is 780.

## How the list was made

- Every `bridge` way in OpenStreetMap and every bridge in the Alberta structure export, within 75 km of downtown Edmonton (53.5444, -113.4909), was compared with `placements.json`. So was everything within 500 m of Highway 2 from Edmonton to Stoney Trail, the Calgary ring road; bridges within 350 m of it were built, and 40 Avenue in Airdrie at 407 m.
- A bridge that was missing and at least 20 m long (roads and railways) or 40 m (footbridges) was built. A few shorter ones over a road or railway are in as well.
- **Left out as small or hidden:** 812 shorter bridges, mostly creek footbridges and farm-road spans under 20 m, and 168 boardwalks.

## How they are built

- **Plan** from OSM. **Levels and edges** from the 1 m federal LiDAR (mostly 2018) where it exists. **Spans and girder type** from the Alberta record where there is one.
- **Assumed:** pier shape, girder count and depth, railings and lane paint. Without an Alberta record, the spans too.
- **No LiDAR:** 79 bridges stand on the sim's own ground (`ON_GROUND`). Check that the far end neither floats nor sinks.
- **Newer than the LiDAR:** the deck height is taken from the twin beside it, or from the clearance over the road below ("height assumed").
- To change one, edit its line in `plain_bridges.json` and run `gen_bridges.py <code>` with a Python that has numpy, shapely, rasterio and Pillow.

## Entwistle

Highway 16 crosses the Pembina River on **one** four-lane deck, not twins: the satellite view and Alberta 75014-1 agree.

| Code | Bridge | Centre | Length, m | Alberta | Note |
| --- | --- | --- | --- | --- | --- |
| Z774 | Yellowhead Highway over the Pembina River, Entwistle | 53.5921, -115.0032 | 313 | 75014-1 |  |
| Z775 | Highway 16A over the Pembina River, Entwistle | 53.5997, -115.0039 | 114 | 07740-2 |  |

## Built within 75 km of downtown Edmonton

| Code | Bridge | Centre | Length, m | Alberta | Note |
| --- | --- | --- | --- | --- | --- |
| Z509 | Highway 18 over Wabash Creek | 54.1522, -113.9455 | 36 | 1252-1 |  |
| Z510 | Township Road 600 over Namepi Creek | 54.1515, -113.0288 | 11 | 13360-1 | no LiDAR |
| Z511 | Highway 18 over Tributary To Redwater River | 54.1445, -113.5297 | 26 | 13055-1 |  |
| Z512 | Lac La Biche Subdivision over Kennedy Creek | 54.1272, -113.1234 | 21 | none | no LiDAR |
| Z513 | Range Road 272 over Wabash Creek | 54.1022, -113.9509 | 21 | 13646-1 |  |
| Z514 | Township Road 592 over Redwater River | 54.0938, -113.5669 | 27 | 1572-1 |  |
| Z515 | Township Road 592 over Redwater River | 54.0942, -113.4750 | 26 | 77302-1 |  |
| Z516 | Range Road 235 over Redwater River | 54.0770, -113.4250 | 29 | 78586-1 |  |
| Z517 | Range Road 234A over Redwater River | 54.0768, -113.4065 | 36 | 246-2 |  |
| Z518 | Range Road 233 over Redwater River | 54.0757, -113.3749 | 21 | 8787-1 |  |
| Z519 | Range Road 205 over Namepi Creek | 54.0779, -112.9757 | 21 | 70267-1 | no LiDAR |
| Z520 | Township Road 590 over Redwater River | 54.0651, -113.5793 | 30 | 1993-1 |  |
| Z521 | Range Road 245 over Redwater River | 54.0711, -113.5756 | 22 | none |  |
| Z522 | Range Road 232 over Redwater River | 54.0735, -113.3501 | 26 | 8136-1 |  |
| Z523 | Township Road 590 over Redwater River | 54.0651, -113.3224 | 26 | 71584-2 |  |
| Z524 | Range Road 12 over Wabash Creek | 54.0594, -114.0515 | 6 | 72948-1 |  |
| Z525 | Range Road 251 over Redwater River | 54.0568, -113.5953 | 21 | 7106-1 |  |
| Z526 | Highway 28 over Namepi Creek | 54.0615, -112.9591 | 22 | 74397-1 | no LiDAR |
| Z527 | Railway bridge over Namepi Creek | 54.0553, -112.9575 | 39 | none | no LiDAR |
| Z528 | Victoria Trail over Waskatenau Creek | 54.0623, -112.7733 | 31 | 849-1 |  |
| Z529 | Range Road 252 over Redwater River | 54.0508, -113.6197 | 26 | 7105-1 |  |
| Z530 | Range Road 231 over Redwater River | 54.0509, -113.2978 | 26 | 9126-1 |  |
| Z531 | Railway bridge | 54.0543, -112.9607 | 22 | none | no LiDAR |
| Z532 | Range Road 253 over Redwater River | 54.0413, -113.6448 | 21 | 7104-1 |  |
| Z533 | Range Road 230 over Redwater River | 54.0414, -113.2731 | 26 | 71253-1 |  |
| Z534 | Township Road 584 over Redwater River | 54.0362, -113.2628 | 26 | 7437-1 |  |
| Z535 | Range Road 225 over Redwater River | 54.0314, -113.2483 | 26 | 9124-1 |  |
| Z536 | Range Road 224 over Redwater River | 54.0229, -113.2237 | 26 | 7436-1 |  |
| Z537 | Range Road 223 over Redwater River | 54.0129, -113.1988 | 31 | 1830-1 |  |
| Z538 | Range Road 222 over Redwater River | 54.0024, -113.1740 | 29 | 1931-1 |  |
| Z539 | Highway 28 over Redwater River | 53.9881, -113.1492 | 43 | 7802-1 |  |
| Z540 | Highway 651 over MacDonald Creek | 53.9778, -114.3245 | 22 | 72807-1 |  |
| Z541 | Township Road 580 over Redwater River | 53.9780, -113.1187 | 30 | 2297-1 |  |
| Z542 | Range Road 215 over Redwater River | 53.9687, -113.0998 | 32 | 7442-1 |  |
| Z543 | Range Road 214 over Redwater River | 53.9594, -113.0750 | 38 | 1760-2 |  |
| Z544 | Range Road 212 over Redwater River | 53.9244, -113.0254 | 33 | 7503-1 |  |
| Z545 | Range Road 210C over Redwater River | 53.8967, -112.9956 | 42 | 839-2 |  |
| Z546 | Township Road 570 over Riviere Qui Barre | 53.8904, -113.9812 | 12 | 1596-1 |  |
| Z547 | Highway 38 over Beaverhill Creek | 53.8892, -112.9500 | 46 | 1766-1 |  |
| Z548 | Range Road 231A over Sturgeon River | 53.8488, -113.2986 | 39 | 879-1 |  |
| Z549 | Range Road 205 over Astotin Creek | 53.8455, -112.9509 | 23 | 74128-1 |  |
| Z550 | Range Road 204 over Beaverhill Creek | 53.8479, -112.9262 | 32 | 13042-1 |  |
| Z551 | 50 Avenue over Sturgeon River | 53.8299, -113.3348 | 102 | 7429-1 |  |
| Z552 | Range Road 203 over Beaverhill Creek | 53.8328, -112.9015 | 47 | none |  |
| Z553 | Local road over Sturgeon River | 53.8180, -113.3676 | 35 | 274-1 |  |
| Z554 | Range Road 201 over Beaverhill Creek | 53.8189, -112.8519 | 30 | 438-1 |  |
| Z555 | Range Road 200 over Beaverhill Creek | 53.8154, -112.8272 | 26 | 9324-1 |  |
| Z556 | Range Road 195 over Beaverhill Creek | 53.8108, -112.8024 | 26 | 427-1 |  |
| Z557 | Range Road 194 over Beaverhill Creek | 53.8051, -112.7776 | 27 | 2156-1 |  |
| Z558 | Secondary Road 642 over Riviere Qui Barre | 53.8034, -113.9232 | 26 | 71146-1 |  |
| Z559 | Township Road 560 over Beaverhill Creek | 53.8028, -112.7565 | 26 | 129-1 |  |
| Z560 | Range Road 193 over Beaverhill Creek | 53.8012, -112.7520 | 26 | 322-1 |  |
| Z561 | Sunnyside Road over Sturgeon River | 53.7814, -113.4216 | 62 | 878-1 |  |
| Z562 | Range Road 241 | 53.7638, -113.4487 | 46 | none |  |
| Z563 | Township Road 553 over Astotin Creek | 53.7603, -113.0665 | 8 | 112-1 |  |
| Z564 | Township Road 552 over Rivière Qui Barre | 53.7452, -113.8708 | 25 | 212-2 |  |
| Z565 | Township Road 552 over Sturgeon River | 53.7454, -113.4655 | 32 | 776-1 |  |
| Z566 | Township Road 552 over Beaverhill Creek | 53.7452, -112.6821 | 21 | 394-1 |  |
| Z567 | Range Road 25 over Sturgeon River | 53.7437, -114.2743 | 21 | 7486-1 |  |
| Z568 | Nikoodi Road over Sturgeon River | 53.7294, -114.4798 | 43 | 74225-1 |  |
| Z569 | Range Road 25 over Sturgeon River | 53.7341, -114.2743 | 21 | 7483-1 |  |
| Z570 | Range Road 21 over Sturgeon River | 53.7262, -114.1754 | 29 | 7484-1 |  |
| Z571 | Highway 37 over Toad Creek | 53.7315, -114.1047 | 26 | 101-1 |  |
| Z572 | Highway 37 over Sturgeon River | 53.7271, -114.0413 | 43 | 690-1 |  |
| Z573 | Range Road 274 over Sturgeon River | 53.7251, -113.9673 | 43 | 71684-1 |  |
| Z574 | Local road over Sturgeon River | 53.7325, -113.5208 | 31 | 593-1 |  |
| Z575 | Range Road 243 over Sturgeon River | 53.7315, -113.4961 | 55 | 570-1 |  |
| Z576 | Range Road 190 over Beaverhill Creek | 53.7290, -112.6783 | 21 | 74920-1 |  |
| Z577 | Highway 43 over Sturgeon River | 53.7174, -114.2826 | 28 | 72810-1, 72810-2 |  |
| Z578 | Township Road 550 over Sturgeon River | 53.7168, -114.1485 | 31 | 228-1 |  |
| Z579 | Range Road 15 over Sturgeon River | 53.7185, -114.1258 | 26 | 8817-1 |  |
| Z580 | Township Road 550A over Sturgeon River | 53.7187, -114.1046 | 20 | 2079-1 |  |
| Z581 | Range Road 10 over Sturgeon River | 53.7246, -114.0019 | 68 | 1636-1 |  |
| Z582 | Range Road 273 over Sturgeon River | 53.7195, -113.9419 | 34 | 70827-2 |  |
| Z583 | Highway 37 over Sturgeon River | 53.7156, -113.9317 | 33 | 7848-1 |  |
| Z584 | Highway 37 over Rivière Qui Barre | 53.7163, -113.8525 | 28 | 2150-2 |  |
| Z585 | Range Road 31A over Sturgeon River | 53.7137, -114.3306 | 30 | 7489-1 |  |
| Z586 | Range Road 271 over Sturgeon River | 53.7131, -113.8609 | 32 | 78734-1 |  |
| Z587 | Highway 44 over Sturgeon River | 53.7115, -113.8186 | 40 | 436-1 |  |
| Z588 | Range Road 185 | 53.7080, -112.6316 | 20 | none |  |
| Z589 | Footbridge over Highway 15 | 53.6993, -113.2217 | 67 | 77544-1 |  |
| Z590 | Township Road 544 over Sturgeon River | 53.6874, -113.7964 | 56 | 334-1 |  |
| Z591 | Range Road 251 over Sturgeon River | 53.6858, -113.5685 | 73 | 7513-2 |  |
| Z592 | Township Road 544 over Ross Creek | 53.6868, -113.1426 | 23 | 151-1 |  |
| Z593 | Local road over Sturgeon River | 53.6842, -114.5915 | 21 | 7622-1 |  |
| Z594 | Range Road 263 over Sturgeon River | 53.6674, -113.7646 | 42 | 1420-1 |  |
| Z595 | Villeneuve Road over Tributary To Sturgeon River | 53.6580, -113.6936 | 20 | 160-1 |  |
| Z596 | Range Road 262 over Sturgeon River | 53.6389, -113.7382 | 42 | 1658-1 |  |
| Z597 | Perron Street over Sturgeon River | 53.6355, -113.6271 | 38 | 506-2 |  |
| Z598 | Range Road 181 over Beaverhill Creek | 53.6357, -112.5326 | 21 | 70049-1 | no LiDAR |
| Z599 | Sangudo Subdivision over Sturgeon River | 53.6309, -113.6335 | 107 | none |  |
| Z600 | Amisk Wâciw Âsokan (Beaver Hills Bridge) | 53.6285, -113.3224 | 248 | none | newer than the LiDAR |
| Z601 | Township Road 540 over Beaverhill Creek | 53.6289, -112.5280 | 8 | 1392-1 | no LiDAR |
| Z602 | Meadowview Drive over Sturgeon River | 53.6176, -113.7155 | 43 | 2212-1 |  |
| Z603 | Range Road 180 over Beaverhill Creek | 53.6097, -112.5083 | 29 | none | no LiDAR |
| Z604 | Highway 44 over Atim Creek | 53.5971, -113.8143 | 36 | 8745-1 |  |
| Z605 | Service road over road | 53.6006, -113.4466 | 102 | none |  |
| Z606 | Township Road 534 over Beaverhill Creek | 53.5998, -112.5014 | 33 | none | no LiDAR |
| Z607 | Winterburn Road NW over Anthony Henday Drive NW | 53.5827, -113.6893 | 30 | 85477-1 |  |
| Z608 | Range Road 40B over Yellowhead Highway | 53.5700, -114.4653 | 76 | 77534-1 |  |
| Z609 | Yellowhead Highway over Range Road 35 | 53.5701, -114.4194 | 36 | 77389-2, 77389-1 |  |
| Z610 | Ramp over Yellowhead Highway | 53.5692, -114.1578 | 147 | 77750-1 |  |
| Z611 | Footbridge over 118 Avenue NW | 53.5703, -113.5065 | 52 | none |  |
| Z612 | Footbridge over Local Road | 53.5703, -113.4572 | 75 | 82242-1 |  |
| Z613 | 82 Street NW over Rat Creek | 53.5600, -113.4673 | 86 | 81893-1 |  |
| Z614 | Footbridge | 53.5627, -113.2654 | 91 | none |  |
| Z615 | Footbridge | 53.5616, -113.2625 | 62 | none |  |
| Z616 | Jasper Avenue NW | 53.5504, -113.4740 | 64 | none |  |
| Z617 | Footbridge over Rowland Road NW | 53.5499, -113.4585 | 62 | 82143-1 |  |
| Z618 | Footbridge over Wayne Gretzky Drive NW | 53.5466, -113.4420 | 70 | 76873-1 |  |
| Z619 | 142 Street NW over Mackinnon Ravine | 53.5387, -113.5656 | 134 | 76867-1 |  |
| Z620 | Footbridge | 53.5385, -113.4951 | 157 | none |  |
| Z621 | Footbridge over 98 Avenue NW | 53.5379, -113.4768 | 46 | 82187-1 |  |
| Z622 | Service road over railway | 53.5364, -113.3710 | 67 | none |  |
| Z623 | 142 Street NW over MacKenzie Ravine | 53.5291, -113.5656 | 122 | 76868-1 |  |
| Z624 | Railway bridge over 109 Street NW | 53.5341, -113.5092 | 30 | none |  |
| Z625 | Footbridge | 53.5276, -113.4862 | 77 | none | newer than the LiDAR |
| Z626 | Service road | 53.5291, -113.0023 | 20 | none |  |
| Z627 | Service road over 170 Street NW | 53.5216, -113.6156 | 30 | 82162-1 |  |
| Z628 | Saskatchewan Drive NW over Fort Hill Road NW | 53.5232, -113.5047 | 48 | 81975-2 |  |
| Z629 | Footbridge over Belgravia Road NW | 53.5067, -113.5322 | 62 | 82156-1 |  |
| Z630 | Hillshire Boulevard | 53.5093, -113.2767 | 28 | none | newer than the LiDAR |
| Z631 | 69 Avenue NW | 53.5025, -113.6651 | 32 | none |  |
| Z632 | Footbridge over Wolf Willow Ravine | 53.5029, -113.6024 | 53 | none |  |
| Z633 | Footbridge over Patricia Ravine | 53.5037, -113.5933 | 54 | none |  |
| Z634 | Whitemud Drive NW over Local Road | 53.5036, -113.5668 | 52 | 76764-2 |  |
| Z635 | Footbridge over Whitemud Creek | 53.5047, -113.5619 | 45 | 85138-1 |  |
| Z636 | Ramp | 53.5049, -113.5360 | 211 | none |  |
| Z637 | Footbridge over creek | 53.4895, -113.6008 | 119 | none |  |
| Z638 | Footbridge over Whitemud Drive NW | 53.4826, -113.5660 | 91 | none | newer than the LiDAR |
| Z639 | Cameron Heights Drive NW | 53.4718, -113.6343 | 28 | none |  |
| Z640 | Footbridge over Terwillegar Drive NW | 53.4616, -113.5872 | 80 | 85164-1 |  |
| Z641 | 23 Avenue NW over Whitemud Creek | 53.4554, -113.5484 | 66 | 191-2 |  |
| Z642 | Footbridge over Whitemud Creek | 53.4617, -113.5483 | 48 | 82243-1 |  |
| Z643 | Local road over creek | 53.4467, -113.6058 | 80 | none | newer than the LiDAR |
| Z644 | Footbridge over Blackmud Creek | 53.4461, -113.5150 | 35 | none |  |
| Z645 | 23 Avenue NW | 53.4540, -113.3539 | 59 | none | newer than the LiDAR |
| Z646 | Camrose Subdivision | 53.4510, -113.3386 | 33 | none |  |
| Z647 | 66 Street NW over Anthony Henday Drive NW | 53.4356, -113.4415 | 97 | 85067-1 |  |
| Z648 | Footbridge | 53.4298, -113.6179 | 53 | none |  |
| Z649 | Rabbit Hill Road NW over Anthony Henday Drive NW | 53.4306, -113.5828 | 146 | none |  |
| Z650 | Ellerslie Road SW over Whitemud Creek | 53.4249, -113.5669 | 47 | 1588-1 |  |
| Z651 | Ellerslie Road SW | 53.4248, -113.4989 | 83 | none |  |
| Z652 | 30 Avenue SW over Blackmud Creek | 53.4067, -113.5180 | 56 | 8609-2 |  |
| Z653 | 41 Avenue SW | 53.3958, -113.6073 | 64 | none | newer than the LiDAR |
| Z654 | Range Road 245B over Blackmud Creek | 53.3872, -113.5174 | 30 | 76920-1 |  |
| Z655 | Genesee Bridge over North Saskatchewan River | 53.3777, -114.2796 | 258 | 74232-1 | no LiDAR |
| Z656 | 73 Avenue SW over Whitemud Creek | 53.3669, -113.6024 | 30 | 1355-1 |  |
| Z657 | Township Road 510 over Blackmud Creek | 53.3668, -113.5167 | 33 | 483-1 |  |
| Z658 | Nisku Spine Road over Blackmud Creek | 53.3564, -113.5127 | 25 | 300-2 | newer than the LiDAR |
| Z659 | 167 Street SW over Whitemud Creek | 53.3546, -113.6105 | 26 | 1267-1 |  |
| Z660 | Highway 626 over Amisk Creek | 53.3524, -112.5562 | 26 | 1271-1 | no LiDAR |
| Z661 | Highway 770 over Local Road | 53.3364, -114.3035 | 89 | 79766-1 | no LiDAR |
| Z662 | 105 Avenue SW over Whitemud Creek | 53.3380, -113.6199 | 34 | 786-1 |  |
| Z663 | Highway 625 over Blackmud Creek | 53.3379, -113.4929 | 33 | 8949-1 |  |
| Z664 | Poundmaker Trail over Amisk Creek | 53.3211, -112.5427 | 47 | 71683-1 | no LiDAR |
| Z665 | Township Road 502A over Strawberry Creek | 53.3113, -114.0525 | 40 | 746-1 | no LiDAR |
| Z666 | Township Road 502 over Whitemud Creek | 53.3088, -113.6373 | 26 | 7072-1 |  |
| Z667 | Range Road 281 over Weed Creek | 53.2999, -113.9804 | 35 | 7066-1 | no LiDAR |
| Z668 | Range Road 265 over Tributary To Conjuring Creek | 53.3005, -113.7811 | 33 | 6546-1 |  |
| Z669 | Range Road 271 over Conjuring Creek | 53.2887, -113.8296 | 26 | 7070-1 |  |
| Z670 | Range Road 185 over Amisk Creek | 53.2866, -112.6114 | 24 | 7649-1 | no LiDAR |
| Z671 | Range Road 15 over Strawberry Creek | 53.2816, -114.1233 | 37 | 6547-1 | no LiDAR |
| Z672 | Township Road 500 over Tributary To Weed Creek | 53.2796, -113.9668 | 21 | 74642-1 | no LiDAR |
| Z673 | Township Road 500 over Conjuring Creek | 53.2796, -113.8219 | 26 | 138-1 |  |
| Z674 | Township Road 500 over Tributary To Conjuring Creek | 53.2796, -113.7443 | 8 | 7065-1 |  |
| Z675 | 50 Street over Queen Elizabeth II Highway | 53.2841, -113.5497 | 198 | 77994-1 | newer than the LiDAR |
| Z676 | Range Road 20A over Strawberry Creek | 53.2730, -114.1706 | 35 | 1248-1 | no LiDAR |
| Z677 | Highway 622 over Strawberry Creek | 53.2732, -114.1588 | 50 | 77212-1 | no LiDAR |
| Z678 | Highway 39 over Whitemud Creek | 53.2651, -113.6392 | 32 | 622-1 |  |
| Z679 | Range Road 184 over Amisk Creek | 53.2732, -112.5870 | 24 | 1519-2 | no LiDAR |
| Z680 | Range Road 23 over Strawberry Creek | 53.2645, -114.2195 | 66 | 72607-1 | no LiDAR |
| Z681 | Range Road 280 over Tributary To Weed Creek | 53.2591, -113.9517 | 21 | 8149-1 | no LiDAR |
| Z682 | Township Road 494 over Tributary To Weed Creek | 53.2506, -113.9485 | 21 | 9653-1 | no LiDAR |
| Z683 | Ramp over Queen Elizabeth II Highway | 53.2527, -113.5617 | 68 | 75522-1 |  |
| Z684 | Range Road 11 over Weed Creek | 53.2409, -114.0246 | 38 | 1720-1 | no LiDAR |
| Z685 | Round Hill Subdivision | 53.2409, -112.5258 | 71 | none | no LiDAR |
| Z686 | Range Road 32 over Strawberry Creek | 53.2251, -114.3429 | 46 | 9204-1 | no LiDAR |
| Z687 | Range Road 31 over Strawberry Creek | 53.2263, -114.3186 | 37 | 72209-1 | no LiDAR |
| Z688 | 52 Street over Weed Creek | 53.2341, -114.0506 | 40 | 7750-1 | no LiDAR |
| Z689 | Range Road 33A over Little Strawberry Creek | 53.2204, -114.3673 | 26 | 8883-1 | no LiDAR |
| Z690 | Breton Subdivision over Weed Creek | 53.2247, -114.0697 | 36 | none | no LiDAR |
| Z691 | Township Road 492 over Weed Creek | 53.2215, -114.0682 | 26 | 2099-1 | no LiDAR |
| Z692 | Township Road 490 over Weed Creek | 53.1924, -114.0680 | 26 | 1266-1 | no LiDAR |
| Z693 | Township Road 484 over Little Strawberry Creek | 53.1633, -114.4112 | 21 | 8880-1 | no LiDAR |
| Z694 | Township Road 482 over Highway 2 | 53.1342, -113.5981 | 71 | 75678-1 | no LiDAR |
| Z695 | Range Road 10 over Weed Creek | 53.1249, -114.0019 | 6 | 72362-1 | no LiDAR |
| Z696 | Highway 616 over Queen Elizabeth II Highway | 53.0905, -113.5982 | 73 | 75667-1 | no LiDAR |
| Z697 | 45 Avenue over Eyot Creek | 53.0906, -113.4774 | 31 | 910-1 |  |
| Z698 | Highway 2A over Pipestone Creek | 53.0792, -113.4659 | 31 | 72548-1 |  |
| Z699 | Range Road 243A over Pipestone Creek | 53.0694, -113.4493 | 33 | 359-1 |  |
| Z700 | Local road over Tributary To Pigeon Lake | 53.0547, -114.1777 | 20 | 1732-1 | no LiDAR |
| Z701 | Range Road 263 over Pipestone Creek | 53.0539, -113.7322 | 8 | 8483-1 | no LiDAR |
| Z702 | Range Road 242 over Pipestone Creek | 53.0491, -113.4151 | 21 | 727-1 |  |
| Z703 | Township Road 472 over Pipestone Creek | 53.0471, -113.4095 | 26 | 6718-1 |  |
| Z704 | Highway 2A over Bigstone Creek | 53.0384, -113.4361 | 33 | 72545-1 |  |
| Z705 | Range Road 234 over Pipestone Creek | 53.0370, -113.3232 | 24 | 368-1 | no LiDAR |
| Z706 | Range Road 232 over Pipestone Creek | 53.0274, -113.2699 | 24 | 264-1 | no LiDAR |
| Z707 | Township Road 470 over Queen Elizabeth II Highway | 53.0179, -113.6282 | 82 | 75722-1 | no LiDAR |
| Z708 | Township Road 470 over Bigstone Creek | 53.0180, -113.4439 | 26 | 168-1 |  |
| Z709 | Range Road 252 over Bigstone Creek | 53.0018, -113.5354 | 21 | 1948-1 | no LiDAR |
| Z710 | Range Road 251 over Bigstone Creek | 52.9991, -113.5114 | 22 | 335-1 | no LiDAR |
| Z711 | Range Road 250 over Bigstone Creek | 52.9964, -113.4870 | 21 | 507-1 | no LiDAR |
| Z712 | Range Road 245 over Bigstone Creek | 53.0015, -113.4628 | 26 | 688-1 |  |
| Z713 | Range Road 231A over Pipestone Creek | 53.0019, -113.2308 | 38 | 261-1 | no LiDAR |
| Z714 | Township Road 464 over Maskwa Creek | 52.9889, -113.5399 | 21 | 245-1 | no LiDAR |
| Z715 | Range Road 231 over Weiller Creek | 52.9856, -113.2203 | 21 | 456-1 | no LiDAR |
| Z716 | Highway 13 over Pipestone Creek | 52.9941, -113.2140 | 32 | 76301-1 | no LiDAR |
| Z717 | Highway 822 over Pipestone Creek | 52.9799, -113.1987 | 36 | 8029-1 | no LiDAR |
| Z718 | Range Road 220 over Battle River | 52.9689, -113.0733 | 38 | 8521-1 | no LiDAR |
| Z719 | Highway 13 over Queen Elizabeth II Highway | 52.9598, -113.6469 | 79 | 75555-1 | no LiDAR |
| Z720 | Highway 613 over Weiller Creek | 52.9597, -113.2782 | 26 | 543-1 | no LiDAR |
| Z721 | Township Road 462 over Battle River | 52.9593, -113.1733 | 55 | 1340-1 | no LiDAR |
| Z722 | Range Road 215A over Battle River | 52.9574, -113.0338 | 30 | 985-1 | no LiDAR |
| Z723 | Range Road 215A | 52.9604, -113.0328 | 108 | none | no LiDAR |
| Z724 | Highway 21 over Battle River | 52.9488, -112.9641 | 42 | 875-1 | no LiDAR |
| Z725 | Township Road 455 over Highway 2 | 52.9162, -113.6440 | 71 | 75723-1 | no LiDAR |
| Z726 | Township Road 454 over Battle River | 52.9016, -113.2031 | 46 | 1440-1 | no LiDAR |
| Z777 | Highway 644 over Redwater River | 53.9490, -113.0621 | 46 | 8495-1 | no LiDAR |
| Z778 | Highway 627 over the mine haul road | 53.4541, -114.4875 | 35 | 79324-1 | no LiDAR |
| Z779 | Range Road 270 over Falun Creek | 53.0000, -113.7757 | 21 | 7434-1 | no LiDAR |

## Along Highway 2, Edmonton to the Calgary ring road

North to south, within 500 m of the highway. The Stoney Trail interchange (Alberta 82401) is the ring road itself, so it is left out.

Already modelled before this:

| Code | Bridge | Near |
| --- | --- | --- |
| Q396 | Calgary Trail / 19 Avenue flyover | 53.450, -113.493 |
| Z444 | CPKC over 13 Avenue | 53.441, -113.486 |
| H27 | Henday / Calgary Trail / Gateway Boulevard | 53.438, -113.491 |
| Q100 | Ellerslie Road | 53.425, -113.493 |
| Q99 | 41 Avenue SW | 53.396, -113.517 |
| Z445 | CPKC over Blackmud Creek | 53.380, -113.519 |
| Q97 | Highway 19 | 53.338, -113.549 |
| Q96 | QE2 / Airport Road | 53.309, -113.549 |
| Q94 | QE2 / 50 Avenue and Black Gold Drive | 53.265, -113.564 |
| Q92 | Highway 2 / Township Road 490 | 53.192, -113.598 |

Built now:

| Code | Bridge | Centre | Length, m | Alberta | Note |
| --- | --- | --- | --- | --- | --- |
| Z651 | Ellerslie Road SW | 53.4248, -113.4989 | 83 | none |  |
| Z654 | Range Road 245B over Blackmud Creek | 53.3872, -113.5174 | 30 | 76920-1 |  |
| Z675 | 50 Street over Queen Elizabeth II Highway | 53.2841, -113.5497 | 198 | 77994-1 | newer than the LiDAR |
| Z683 | Ramp over Queen Elizabeth II Highway | 53.2527, -113.5617 | 68 | 75522-1 |  |
| Z694 | Township Road 482 over Highway 2 | 53.1342, -113.5981 | 71 | 75678-1 | no LiDAR |
| Z696 | Highway 616 over Queen Elizabeth II Highway | 53.0905, -113.5982 | 73 | 75667-1 | no LiDAR |
| Z707 | Township Road 470 over Queen Elizabeth II Highway | 53.0179, -113.6282 | 82 | 75722-1 | no LiDAR |
| Z719 | Highway 13 over Queen Elizabeth II Highway | 52.9598, -113.6469 | 79 | 75555-1 | no LiDAR |
| Z725 | Township Road 455 over Highway 2 | 52.9162, -113.6440 | 71 | 75723-1 | no LiDAR |
| Z727 | Secondary Highway 611 over Queen Elizabeth II Highway | 52.8434, -113.6439 | 69 | 75724-1 | no LiDAR |
| Z728 | Menaik Road over Queen Elizabeth II Highway | 52.7854, -113.6439 | 83 | 75725-1 | no LiDAR |
| Z729 | Township Road 435 over Queen Elizabeth II Highway | 52.7417, -113.6438 | 70 | 75726-1 | no LiDAR |
| Z730 | Queen Elizabeth II Highway over Highway 53 | 52.6762, -113.6514 | 53 | 75651-1, 75651-2 |  |
| Z731 | Queen Elizabeth II Highway over Battle River | 52.6580, -113.6611 | 48 | 75535-2, 75535-1 |  |
| Z732 | Matejka Road over Queen Elizabeth II Highway | 52.6385, -113.6637 | 81 | 75754-1 |  |
| Z733 | Queen Elizabeth II Highway over Wolf Creek | 52.6223, -113.6635 | 20 | 75623-3, 75623-4 | no LiDAR |
| Z734 | Queen Elizabeth II Highway Northbound over Highway 604 | 52.5796, -113.6630 | 36 | 75661-1, 75661-2 | no LiDAR |
| Z735 | Ramp over Queen Elizabeth II Highway | 52.5591, -113.6628 | 99 | 75644-1 | no LiDAR |
| Z736 | C and E Trail over Queen Elizabeth II Highway | 52.5110, -113.6862 | 91 | 75341-1 | no LiDAR |
| Z737 | Queen Elizabeth II Highway over Highway 12 | 52.4632, -113.7849 | 59 | 75340-1, 75340-2 | no LiDAR |
| Z738 | Queen Elizabeth II Highway over Hoadley Subdivision | 52.4434, -113.8049 | 49 | 75339-1, 75339-2 | no LiDAR |
| Z739 | Highway 597 over Queen Elizabeth II Highway | 52.3749, -113.8216 | 80 | 76565-2 | no LiDAR |
| Z740 | Queen Elizabeth II Highway over Blindman River | 52.3581, -113.8350 | 96 | 75338-2 | no LiDAR |
| Z741 | Queen Elizabeth II Highway over Brazeau Subdivision | 52.3377, -113.8513 | 58 | 75337-2, 75337-1 |  |
| Z742 | Township Road 390 over Queen Elizabeth II Highway | 52.3175, -113.8611 | 80 | 75336-1 |  |
| Z744 | Edgar Industrial Drive over Red Deer Subdivision | 52.2886, -113.8555 | 43 | 80646-1, 81557-1 |  |
| Z743 | Highway 11 over Queen Elizabeth II Highway | 52.2873, -113.8611 | 104 | 75420-5, 75420-1 |  |
| Z746 | Queen Elizabeth II Highway over Red Deer River | 52.2685, -113.8631 | 179 | 75335-1 |  |
| Z745 | Red Deer Subdivision over Red Deer River | 52.2679, -113.8639 | 167 | none |  |
| Z748 | Footbridge over Red Deer River | 52.2636, -113.8502 | 178 | none |  |
| Z747 | Township Road 382 | 52.2592, -113.8578 | 91 | none | newer than the LiDAR |
| Z750 | Footbridge | 52.2513, -113.8411 | 71 | none |  |
| Z749 | 32 Street over Queen Elizabeth II Highway | 52.2489, -113.8414 | 72 | 75334-1 |  |
| Z751 | Queen Elizabeth II Highway over Taylor Drive | 52.2324, -113.8229 | 73 | 75332-4, 75332-5 |  |
| Z752 | Ramp over Queen Elizabeth II Highway | 52.2277, -113.8158 | 188 | 75331-5 |  |
| Z753 | McKenzie Road over Queen Elizabeth II Highway | 52.2012, -113.8142 | 94 | 79481-1 |  |
| Z754 | Highway 42 over Queen Elizabeth II Highway | 52.1430, -113.8139 | 100 | 77349-1 |  |
| Z755 | Township Road 354 over Queen Elizabeth II Highway | 52.0263, -113.9307 | 62 | 75945-1 | no LiDAR |
| Z756 | Highway 54 over Queen Elizabeth II Highway | 52.0024, -113.9621 | 94 | 79076-1 | no LiDAR |
| Z758 | Highway 27 over Queen Elizabeth II Highway | 51.7944, -114.0254 | 61 | 76158-1 | no LiDAR |
| Z759 | Highway 582 over Queen Elizabeth II Highway | 51.6639, -114.0255 | 73 | 77129-1 | no LiDAR |
| Z760 | Highway 581 over Highway 2 | 51.5620, -114.0251 | 73 | 77426-1 | no LiDAR |
| Z761 | Township Road 292 over Queen Elizabeth II Highway | 51.4747, -114.0251 | 68 | 77910-1 |  |
| Z762 | Township Road 285 over Queen Elizabeth II Highway | 51.4312, -114.0019 | 78 | 78123-1 |  |
| Z763 | Township Road 282 over Queen Elizabeth II Highway | 51.3873, -114.0019 | 76 | 77919-1 |  |
| Z764 | Veterans Boulevard NE over Queen Elizabeth II Highway | 51.3000, -114.0018 | 96 | 76848-2 |  |
| Z765 | Footbridge over Queen Elizabeth II Highway | 51.2830, -114.0015 | 129 | 78222-1 |  |
| Z766 | Ramp over Yankee Valley Boulevard SE | 51.2708, -114.0015 | 75 | 76849-10, 76849-2 |  |
| Z768 | 40 Avenue SW over Queen Elizabeth II Highway | 51.2565, -114.0015 | 94 | 84102-1 | height assumed |
| Z767 | 40 Avenue SW over Main Street S | 51.2564, -114.0051 | 26 | 84209-1 | height assumed |
| Z776 | 40 Avenue SW over Red Deer Subdivision | 51.2563, -114.0083 | 97 | 84184-1, 84184-2 | newer than the LiDAR |
| Z769 | Township Road 263 over Nose Creek | 51.2272, -113.9968 | 26 | 72109-1 |  |
| Z770 | Township Road 262 over Queen Elizabeth II Highway | 51.2126, -114.0015 | 88 | 76850-1 |  |
| Z771 | Township Road 262 over Nose Creek | 51.2125, -113.9967 | 20 | 1015-3 | newer than the LiDAR |
| Z772 | Ramp over Queen Elizabeth II Highway | 51.1977, -114.0015 | 106 | 84105-1 |  |
| Z773 | Railway bridge over Nose Creek | 51.1868, -114.0061 | 47 | none |  |

## Left out, with the reason

- **Z757, removed 2026-12-28:** OSM way 1485534580, tagged as a bridge and named "Scale", is a truck scale in an industrial yard (51.8109, -114.0226).
- **Less than 1.7 m between deck and ground in the 2018 LiDAR (or built later): nothing to see:** Range Road 260 (54.1736, -113.7505); Range Road 222 (53.7703, -113.1735); service (53.7365, -113.2307); path (53.5652, -112.8073); service (53.4970, -113.3743); service (53.4917, -113.3729); 44 Avenue NW (53.4839, -113.4253); Range Road 220 (53.4274, -113.0988).
- **Service road over a covered area, not a visible bridge:** service (53.6184, -113.7132); service (53.6166, -113.7109); service (53.6166, -113.7099).
- **Built after the 2018 LiDAR over a lowered Yellowhead Trail; the trench is not in the terrain:** 127 Street NW and path (53.5809, -113.5414).
- **Light rail built after the 2018 LiDAR, height unknown:** rail (53.5842, -113.5270); rail (53.5310, -113.3947).
- **Inside the CYXD airport area (NAIT):** footway (53.5703, -113.5043); footway (53.5676, -113.5030); footway (53.5688, -113.5015); footway (53.5698, -113.5007).
- **Indoor pedway between buildings:** footway (53.5560, -113.4960); footway (53.5471, -113.5088); footway (53.5250, -113.5284); Pedway (53.5281, -113.5284); Tory-Hub Pathway (53.5276, -113.5211); Pedway (53.5192, -113.5242); Pedway (53.5229, -113.5233); Pedway (53.5197, -113.5222).
- **Parkade ramp:** service and footway (53.5385, -113.4951).
- **Ramp of the West Edmonton Mall parkades:** service (53.5213, -113.6276); service (53.5209, -113.6232); service (53.5204, -113.6173).
- **Sidewalk of the West Edmonton Mall road bridge:** service and cycleway (53.5216, -113.6156).
- **Mill Creek ravine set, not to grow (PRIORITY section 9):** Mill Creek Trestle Bridge (53.5124, -113.4697); cycleway (53.5085, -113.4646); cycleway (53.5096, -113.4639).
- **Edmonton International Airport terminal roads and pedways (the airport's own scenery):** Airport Road and South Pedway and North Pedway (53.3079, -113.5838).
- **Small ones within 500 m of Highway 2:** footway (53.2609, -113.5670), 17 m; Queen Elizabeth II Highway (52.6495, -113.6636), 15 m; C&E Trail (52.2481, -113.8440), 27 m; Range Road 275 (52.2423, -113.8378), 21 m; C&E Trail (52.2480, -113.8439), 24 m; cycleway (51.2659, -114.0035), 20 m; footway (52.2757, -113.8620), 40 m; footway (52.2739, -113.8627), 15 m; Heritage Ranch Trail (52.2619, -113.8533), 15 m; Sierra Springs Drive SE (51.2659, -114.0036), 19 m; motorway_link (52.5071, -113.6894), 16 m; Main Street S (51.2420, -114.0032), 18 m; cycleway (51.2566, -114.0051), 28 m.
- **Queen Elizabeth II Highway over the Leduc rail line (Q98, 53.3797, -113.5196):** a buried 1936 frame. Nothing shows from the air.
- **Yellowhead Trail at 118 Street (Y74):** still under construction in OSM.
- **Under construction in OSM:** Terwillegar Drive over the Henday, and Ellerslie Road at Whitemud Creek (the new spans).
- **Service road and footbridge in Airdrie (51.2689, -114.0079):** the LiDAR shows flat ground.

## In the Alberta export, but with no bridge in OpenStreetMap

Not built: mostly trail and utility bridges with no line to place them on. 20 m or longer, within 75 km. Three on real roads were built from the road's own line: Highway 644 at Redwater, Highway 627 at the mine haul road, and Range Road 270 at Falun Creek.

| Alberta | Where | Centre | Length, m | Year | Why |
| --- | --- | --- | --- | --- | --- |
| 736-1 | Blackmud creek bridge on local road near leduc | 53.3088, -113.4944 | 20 | 1980 | OSM shows a culvert |
| 6825-3 | 107 street over 97 avenue flyover (legislature tunnel) at edmonton | 53.5343, -113.5049 | 30 | 1982 | no line in OSM |
| 70791-1 | Blackmud creek bridge on local road near edmonton | 53.4144, -113.5164 | 30 | 1972 | no road there now, only trails |
| 82073-1 | Local road over ravine at edmonton | 53.6085, -113.3641 | 72 | 1964 | no line in OSM |
| 82146-1 | Utility bridge over whitemud creek at edmonton | 53.4953, -113.5608 | 229 | 1965 | no line in OSM |
| 82163-1 | Cnr over 97 street at edmonton | 53.5479, -113.4877 | 21 | 1930 | no line in OSM |
| 82165-1 | Ravine bridge on local road near riverside gc | 53.5526, -113.4528 | 52 | 1977 | no line in OSM |
| 82207-1 | Low area bridge on local road near ormsby ped | 53.4984, -113.6412 | 31 | 1910 | no line in OSM |
| 82233-1 | Mill creek bridge on local road near mill creek ped | 53.5283, -113.4787 | 25 | 1910 | no line in OSM |
| 82234-1 | Whitemud creek bridge on local road near whitemudpark | 53.4997, -113.5607 | 31 | 1994 | no line in OSM |
| 82244-1 | Local road bridge on pedestrian trail, in edmonton | 53.5236, -113.6152 | 73 | 1988 | no line in OSM |
| 85057-1 | Whitemud creek bridge on local road near wmud creek ped | 53.4954, -113.5607 | 24 | 1994 | no line in OSM |
| 85059-1 | Whitemud creek bridge on local road near wmud creek ped | 53.4707, -113.5637 | 27 | 1994 | no line in OSM |
| 85328-1 | Pipeline overpass on baseline road, in edmonton | 53.5400, -113.3578 | 56 | 2019 | no line in OSM |
| 85335-1 | Pipeline overpass on local road, in edmonton | 53.5487, -113.3650 | 37 | 2019 | no line in OSM |
| 85467-1 | Sturgeon river bridge on pedestrian trail, 8 km e of gibbons | 53.8144, -113.2619 | 35 | 2026 | no line in OSM |

## Calgary ring road (Z780 to Z897)

Stoney Trail and Tsuut'ina Trail, added 2026-12-28: 118 sites, 188 decks, in the `calgary` package. Found and fitted with the scripts in `tools/plain/`. **Not yet built or seen in the sim.**

- "From LiDAR" means the deck itself was measured. "After the LiDAR" means it was built later (mostly the west side, opened 2023): its height is the twin deck's, or the clearance over what it crosses. Check those first, as the ground around them in the LiDAR is also from before the road.
- Left out: 60 Street NE, 11 Street NE, 130 Avenue SE and Memorial Drive E (proposed or under construction), boardwalks, and bridges shorter than the limits above.
- Z799 is one deck for both carriageways and a ramp. Z837 is a flyover above two other bridges.

| Code | Bridge | Decks | Longest | Opened | Height |
|---|---|---|---|---|---|
| Z780 | Ramp over Stoney Trail NE | 1 | 106 m | 2022 | after the LiDAR |
| Z781 | Stoney Trail NE over Red Deer Subdivision | 2 | 114 m | 2007 | from LiDAR |
| Z782 | Stoney Trail NE over Nose Creek | 2 | 79 m | 2009 | from LiDAR |
| Z783 | Ramp over a ramp | 1 | 52 m | 2009 | from LiDAR |
| Z784 | Ramp over Deerfoot Trail NE | 3 | 221 m | 2007, 2009 | from LiDAR |
| Z785 | Ramp over Stoney Trail NE | 1 | 92 m | 2009 | from LiDAR |
| Z786 | MÃ©tis Trail NE over Stoney Trail NE | 1 | 112 m | 2009 | from LiDAR |
| Z787 | 14 Street NW over Stoney Trail NW | 2 | 109 m | 2021 | from LiDAR |
| Z788 | 1 Street NE over Stoney Trail NE | 3 | 104 m | 2010, 2023 | mixed |
| Z789 | Deerfoot Trail NE over Stoney Trail NE | 2 | 53 m | 2007, 2009 | from LiDAR |
| Z790 | Ramp over Deerfoot Trail NE | 1 | 108 m | 2009 | from LiDAR |
| Z791 | Ramp over Stoney Trail NE | 1 | 136 m | 2009 | from LiDAR |
| Z792 | Beddington Trail NW over Stoney Trail NW | 2 | 118 m | 2008 | from LiDAR |
| Z793 | Stoney Trail NW over West Nose Creek | 2 | 43 m | 2006 | from LiDAR |
| Z794 | Stoney Trail NW over West Nose Creek | 2 | 57 m | 2009 | from LiDAR |
| Z795 | Sarcee Trail NW over Stoney Trail NW | 2 | 135 m | 2008 | from LiDAR |
| Z796 | Shaganappi Trail NW over Stoney Trail NW | 3 | 129 m | 2007, 2023 | mixed |
| Z797 | Ramp over Stoney Trail NE | 1 | 100 m | 2009 | from LiDAR |
| Z798 | Footbridge over Stoney Trail NW | 1 | 142 m | 2010 | from LiDAR |
| Z799 | Country Hills Boulevard Northwest over Stoney Trail NW | 1 | 117 m | 2008 | from LiDAR |
| Z800 | Ramp over Stoney Trail NE | 1 | 114 m | 2009 | from LiDAR |
| Z801 | Ramp over Northwest Line | 1 | 120 m | 2011 | from LiDAR |
| Z802 | Crowchild Trail NW over Stoney Trail NW | 4 | 207 m | 2008 | from LiDAR |
| Z803 | Crowchild Trail NW over a ramp | 4 | 52 m | 2011 | from LiDAR |
| Z804 | 80 Avenue NE over Stoney Trail NE | 1 | 87 m |  | after the LiDAR |
| Z805 | Footbridge over Stoney Trail NW | 1 | 164 m |  | from LiDAR |
| Z806 | Stoney Trail NW over Scenic Acres Link NW | 3 | 66 m | 2009, 2021 | from LiDAR |
| Z807 | Nose Hill Drive NW over Stoney Trail NW | 1 | 115 m | 2014 | from LiDAR |
| Z808 | Stoney Trail NW over Bow River | 2 | 476 m | 1998 | mixed |
| Z809 | Stoney Trail NW over Laggan Subdivision | 3 | 171 m | 1998, 2015 | from LiDAR |
| Z810 | McKnight Boulevard NE over Stoney Trail NE | 1 | 121 m | 2008 | from LiDAR |
| Z811 | Ramp over a ramp | 1 | 74 m | 2020 | from LiDAR |
| Z812 | Ramp over a ramp | 1 | 46 m | 2023 | from LiDAR |
| Z813 | Ramp over 16 Avenue NW | 1 | 97 m | 2023 | from LiDAR |
| Z814 | Stoney Trail NW over a ramp | 2 | 46 m | 2022, 2023 | mixed |
| Z815 | Stoney Trail NW over 16 Avenue NW | 3 | 102 m | 2007, 2022 | mixed |
| Z816 | Ramp over 1 Avenue SW | 1 | 36 m | 2023 | after the LiDAR |
| Z817 | Stoney Trail SW over 1 Avenue SW | 4 | 94 m | 2023 | from LiDAR |
| Z818 | Ramp over 16 Avenue NW | 1 | 110 m | 2022 | after the LiDAR |
| Z819 | Ramp over a ramp | 4 | 109 m | 2007, 2022, 2023 | mixed |
| Z820 | Ramp over 16 Avenue NW | 1 | 124 m | 2007 | from LiDAR |
| Z821 | Ramp over Local Road | 1 | 62 m | 2023 | after the LiDAR |
| Z822 | Old Banff Coach Road SW over Stoney Trail SW | 2 | 110 m | 2023 | after the LiDAR |
| Z823 | Ramp over 16 Avenue NE | 1 | 115 m | 2009 | from LiDAR |
| Z824 | Ramp over a ramp | 1 | 71 m | 2009 | from LiDAR |
| Z825 | Stoney Trail NE over a ramp | 1 | 28 m | 2009 | from LiDAR |
| Z826 | Stoney Trail NE over 16 Avenue NE | 2 | 86 m | 2009 | from LiDAR |
| Z827 | Stoney Trail NE over a ramp | 1 | 28 m | 2009 | from LiDAR |
| Z828 | Ramp over 16 Avenue NE | 1 | 96 m | 2009 | from LiDAR |
| Z829 | Ramp over a ramp | 1 | 70 m | 2009 | from LiDAR |
| Z830 | Stoney Trail NE over Three Hills Subdivision | 1 | 23 m | 2009 | from LiDAR |
| Z831 | Stoney Trail NE over a ramp | 2 | 37 m | 2009 | from LiDAR |
| Z832 | Stoney Trail NE over Three Hills Subdivision | 1 | 29 m | 2009 | from LiDAR |
| Z833 | Bow Trail SW over Stoney Trail SW | 3 | 106 m | 2023 | after the LiDAR |
| Z834 | 17 Avenue SW over Stoney Trail SW | 3 | 91 m | 2023 | after the LiDAR |
| Z835 | 17 Avenue SE over Stoney Trail SE | 2 | 106 m | 2013 | from LiDAR |
| Z836 | Ramp over a ramp | 1 | 56 m | 2023 | after the LiDAR |
| Z837 | Stoney Trail SW over Stoney Trail | 3 | 224 m | 2023 | after the LiDAR |
| Z838 | Peigan Trail SE over Stoney Trail SE | 2 | 89 m | 2013 | from LiDAR |
| Z839 | 69 Street SW over Stoney Trail SW | 3 | 178 m | 2021 | from LiDAR |
| Z840 | Westhills Way SW over Glenmore Trail SW | 1 | 176 m | 2021 | from LiDAR |
| Z841 | Ramp over Local Road | 1 | 34 m | 2021 | from LiDAR |
| Z842 | Glenmore Trail SW over Stoney Trail SW | 1 | 127 m | 2021 | from LiDAR |
| Z843 | Stoney Trail SW over Sarcee Trail SW | 2 | 52 m | 2021 | from LiDAR |
| Z844 | Glenmore Trail SW over Sarcee Trail SW | 4 | 211 m | 2021 | from LiDAR |
| Z845 | Stoney Trail SE over Drumheller Subdivision | 3 | 43 m |  | mixed |
| Z846 | Tsuut'ina Parkway over Stoney Trail SW | 1 | 176 m | 2021 | from LiDAR |
| Z847 | Ramp over road | 1 | 67 m |  | from LiDAR |
| Z848 | 61 Avenue SE over Stoney Trail SE | 1 | 89 m | 2013 | from LiDAR |
| Z849 | Weaselhead Road over Elbow River | 1 | 147 m | 2021 | from LiDAR |
| Z850 | Tsuut'ina Trail over Elbow River | 1 | 148 m | 2021 | from LiDAR |
| Z851 | Tsuut'ina Trail over Elbow River | 1 | 149 m | 2021 | from LiDAR |
| Z852 | Ramp over Tsuut'ina Trail | 1 | 191 m |  | from LiDAR |
| Z853 | Glenmore Trail SE over Stoney Trail SE | 1 | 110 m | 2013 | from LiDAR |
| Z854 | Stoney Trail SE over Western Headworks Main Canal | 2 | 75 m | 2013 | from LiDAR |
| Z855 | Ramp over Buffalo Run Boulevard | 1 | 189 m | 2021 | from LiDAR |
| Z856 | Tsuut'ina Trail over Buffalo Run Boulevard | 2 | 78 m | 2021 | from LiDAR |
| Z857 | Footbridge over Stoney Trail | 1 | 223 m | 2021 | from LiDAR |
| Z858 | Ramp over Buffalo Run Boulevard | 1 | 82 m | 2021 | from LiDAR |
| Z859 | Stoney Trail SE over Brooks Subdivision | 3 | 55 m | 2013 | from LiDAR |
| Z860 | Ramp over 114 Avenue SE | 2 | 38 m | 2013 | from LiDAR |
| Z861 | 114 Avenue SE over creek | 2 | 28 m | 2013 | from LiDAR |
| Z862 | 130 Avenue SW over Stoney Trail | 1 | 166 m | 2021 | from LiDAR |
| Z863 | Tsuut'ina Trail over Fish Creek | 1 | 258 m | 2021 | from LiDAR |
| Z864 | Tsuut'ina Trail over Fish Creek | 1 | 258 m | 2021 | from LiDAR |
| Z865 | Fish Creek Boulevard SW over Stoney Trail SW | 1 | 182 m | 2021 | from LiDAR |
| Z866 | 162 Avenue SW over Stoney Trail SW | 2 | 172 m | 2021 | from LiDAR |
| Z867 | 52 Street SE over Stoney Trail SE | 2 | 84 m | 2013 | from LiDAR |
| Z868 | Rotary/Mattamy Greenway (south) | 1 | 180 m |  | from LiDAR |
| Z869 | Highway 22X over Stoney Trail SE | 1 | 111 m | 2013 | from LiDAR |
| Z870 | Ramp over Stoney Trail SE | 1 | 113 m | 2013 | from LiDAR |
| Z871 | 88 Street SE over Highway 22X | 2 | 78 m | 2013 | from LiDAR |
| Z872 | Ramp over Stoney Trail SW | 1 | 78 m | 2021 | from LiDAR |
| Z873 | Ramp over Macleod Trail SE | 1 | 101 m | 2021 | from LiDAR |
| Z874 | Cranston Boulevard SE over Stoney Trail SE | 1 | 95 m | 2013 | from LiDAR |
| Z875 | Ramp over a ramp | 1 | 29 m | 2013 | from LiDAR |
| Z876 | Ramp over Stoney Trail SE | 1 | 136 m | 2013 | from LiDAR |
| Z877 | Stoney Trail SE over Deerfoot Trail SE | 2 | 80 m | 2000 | from LiDAR |
| Z878 | Ramp over Deerfoot Trail SE | 1 | 116 m | 2013 | from LiDAR |
| Z879 | Ramp over Highway 2 | 1 | 162 m | 2013 | from LiDAR |
| Z880 | Ramp over Stoney Trail SE | 1 | 70 m | 2013 | from LiDAR |
| Z881 | Ramp over Stoney Trail SE | 1 | 86 m | 2013 | from LiDAR |
| Z882 | Ramp over Spruce Meadows Trail SW | 1 | 117 m | 2021 | from LiDAR |
| Z883 | Spruce Meadows Trail SW over Stoney Trail SW | 1 | 77 m | 2021 | from LiDAR |
| Z884 | James McKevitt Road SW over Stoney Trail SW | 2 | 130 m | 2021 | from LiDAR |
| Z885 | Ramp over a ramp | 1 | 55 m | 2021 | from LiDAR |
| Z886 | 6 Street SW over Stoney Trail SW | 1 | 113 m | 2021 | from LiDAR |
| Z887 | Stoney Trail SE over Aldersyde Subdivision | 1 | 65 m | 2021 | from LiDAR |
| Z888 | Stoney Trail SE over Aldersyde Subdivision | 1 | 65 m | 2021 | from LiDAR |
| Z889 | Ramp over a ramp | 1 | 36 m | 2021 | from LiDAR |
| Z890 | Stoney Trail SE over a ramp | 2 | 30 m | 2021 | from LiDAR |
| Z891 | Ramp over Macleod Trail SE | 1 | 70 m | 2021 | from LiDAR |
| Z892 | Stoney Trail SE over Macleod Trail S | 2 | 90 m | 2021 | from LiDAR |
| Z893 | Ramp over Macleod Trail S | 1 | 82 m | 2021 | from LiDAR |
| Z894 | Stoney Trail SE over a ramp | 4 | 37 m | 2021 | from LiDAR |
| Z895 | Chaparral Boulevard SE over Stoney Trail SE | 1 | 104 m | 2013 | from LiDAR |
| Z896 | Stoney Trail SE over Bow Bottom Trail SE | 2 | 207 m | 2007 | from LiDAR |
| Z897 | Footbridge over Bow River | 1 | 84 m |  | after the LiDAR |

## Calgary, Highway 2 (Z898 to Z973)

Deerfoot Trail through the city, then Highway 2 south to 85 km from CYYC (Mosquito Creek, north of Nanton), added 2026-12-28: 76 sites, 118 decks, in the `calgary` package. The north side, from Stoney Trail to 85 km out, was already built (Z758 to Z773, Z776). **Not yet built or seen in the sim.**

- **Check first in the sim:** the 8 decks built after the LiDAR, all where Deerfoot was rebuilt at Glenmore Trail (Z942) and Anderson Road (Z946, Z947, Z949, Z950, Z951). Their heights are the twin deck's, or the clearance over what they cross.
- **Z935:** the G.T.P. line crosses the Bow on a through truss about 10 m high. The LiDAR shows its place and height; three equal spans are assumed.
- **Left out:** the airport interchange south of Stoney Trail and the extra Anderson Road ramps still marked proposed or under construction in OSM; the weigh scale at 51.811, -114.023; three farm tracks near High River (50.663, -113.852) where the LiDAR shows no deck; and bridges more than 350 m from the highway, such as Glenmore Trail and 17 Avenue SE over the Bow (those two are in the river list).

| Code | Bridge | Decks | Longest | Opened | Height |
| --- | --- | --- | --- | --- | --- |
| Z898 | Country Hills Boulevard NE over Deerfoot Trail NE | 1 | 139 m | 2002 | from LiDAR |
| Z899 | 96 Avenue NE over Nose Creek | 2 | 88 m |  | from LiDAR |
| Z900 | Deerfoot Trail NE over Airport Trail NE | 2 | 74 m | 2000 | from LiDAR |
| Z901 | Ramp over Red Deer Subdivision | 1 | 157 m | 1992 | from LiDAR |
| Z902 | Beddington Trail NE over Red Deer Subdivision | 1 | 214 m | 1993 | from LiDAR |
| Z903 | 64 Avenue NE over Red Deer Subdivision | 1 | 44 m | 1970 | from LiDAR |
| Z904 | Red Deer Subdivision over Nose Creek | 1 | 40 m |  | from LiDAR |
| Z905 | 64 Avenue NE over Deerfoot Trail NE | 1 | 79 m | 1970 | from LiDAR |
| Z906 | McKnight Boulevard NE over Red Deer Subdivision | 2 | 41 m | 1970 | from LiDAR |
| Z907 | McKnight Boulevard NE over Deerfoot Trail NE | 1 | 103 m | 1970 | from LiDAR |
| Z908 | 32 Avenue NE over Red Deer Subdivision | 2 | 69 m | 1976 | from LiDAR |
| Z909 | 32 Avenue NE over Deerfoot Trail NE | 2 | 90 m | 1976 | from LiDAR |
| Z910 | 16-32 Deerfoot Pedestrian Overpass | 1 | 96 m |  | from LiDAR |
| Z911 | 16 Avenue NE over Red Deer Subdivision | 1 | 99 m | 1971 | from LiDAR |
| Z912 | 16 Avenue NE over Red Deer Subdivision | 1 | 104 m | 1971 | from LiDAR |
| Z913 | 16 Avenue NE over Deerfoot Trail NE | 1 | 88 m | 1971 | from LiDAR |
| Z914 | 16 Avenue NE over Deerfoot Trail NE | 1 | 95 m | 1971 | from LiDAR |
| Z915 | 8 Avenue NE over Red Deer Subdivision | 1 | 260 m | 1978 | from LiDAR |
| Z916 | Red Deer Subdivision over Nose Creek | 2 | 37 m |  | from LiDAR |
| Z917 | Memorial Drive NE over Nose Creek | 4 | 115 m | 1969/1979 | from LiDAR |
| Z918 | Footbridge over Nose Creek at Memorial Drive | 1 | 30 m | 1975 | from LiDAR |
| Z919 | Memorial Drive SE over Deerfoot Trail NE | 1 | 70 m | 1973 | from LiDAR |
| Z920 | Memorial Drive SE over Deerfoot Trail SE | 3 | 95 m | 1974 | from LiDAR |
| Z921 | Memorial Drive SE over a ramp | 3 | 44 m | 2000 | from LiDAR |
| Z922 | Deerfoot Trail Overpass | 1 | 170 m | 1975 | from LiDAR |
| Z923 | Red Deer Subdivision over Bow River | 1 | 185 m |  | from LiDAR |
| Z924 | 17 Avenue SE over Deerfoot Trail SE | 2 | 83 m | 1974 | from LiDAR |
| Z925 | 17 Avenue Transitway over Deerfoot Trail SE | 1 | 165 m |  | from LiDAR |
| Z926 | 17 Avenue SE over Western Headworks Main Canal | 3 | 89 m | 1980 | from LiDAR |
| Z927 | 17 Avenue Transitway over Western Headworks Main Canal | 1 | 116 m |  | from LiDAR |
| Z928 | Gosling Way SE over Western Headworks Main Canal | 1 | 74 m | 1978 | from LiDAR |
| Z929 | Deerfoot Trail SE over Western Headworks Main Canal | 2 | 110 m | 1979 | from LiDAR |
| Z930 | Ramp over Deerfoot Trail SE | 1 | 86 m | 1979 | from LiDAR |
| Z931 | Gosling Way SE over Deerfoot Trail SE | 1 | 81 m | 1980 | from LiDAR |
| Z932 | Calgary Industrial Line over Deerfoot Trail SE | 1 | 87 m |  | from LiDAR |
| Z933 | Deerfoot Trail SE over Bow River | 2 | 224 m | 1978 | from LiDAR |
| Z934 | Ogden Road SE over Bow River | 2 | 214 m | 1981 | from LiDAR |
| Z935 | G.T.P. Line over Bow River | 4 | 151 m |  | from LiDAR |
| Z936 | 50 Avenue SE over Brooks Subdivision | 1 | 180 m | 1998 | from LiDAR |
| Z937 | G.T.P. Line over Western Headworks Main Canal | 1 | 76 m |  | from LiDAR |
| Z938 | Deerfoot Trail SE over Brooks Subdivision | 2 | 250 m | 1980 | from LiDAR |
| Z939 | Ramp over Deerfoot Trail SE | 1 | 113 m | 1979 | from LiDAR |
| Z940 | Glenmore Trail SE over 11 Street SE | 3 | 38 m | 1979 | from LiDAR |
| Z941 | Heritage Drive SE over Deerfoot Trail SE | 1 | 65 m | 1980 | from LiDAR |
| Z942 | Deerfoot Trail SE over Glenmore Trail SE | 2 | 117 m | 1981 | 1 of 2 after the LiDAR |
| Z943 | Deerfoot Trail ramp near Heritage Meadows | 1 | 44 m |  | from LiDAR |
| Z944 | Deerfoot Trail SE over Heritage Meadows Way SE | 1 | 30 m | 1980 | from LiDAR |
| Z945 | Southland Drive SE over Deerfoot Trail SE | 1 | 82 m | 1982 | from LiDAR |
| Z946 | Anderson Road ramp over a ramp | 1 | 120 m |  | after the LiDAR |
| Z947 | Anderson Road loop ramp over Deerfoot Trail SE | 1 | 218 m |  | after the LiDAR |
| Z948 | Bow Bottom Trail SE over Deerfoot Trail ramps | 4 | 80 m | 1982 | from LiDAR |
| Z949 | Deerfoot Trail SE over a ramp | 2 | 40 m | 1982 | 1 of 2 after the LiDAR |
| Z950 | Deerfoot Trail SE over Bow Bottom Trail SE | 2 | 62 m | 1982 | after the LiDAR |
| Z951 | Deerfoot Trail SE over Bow River | 3 | 214 m | 1982 | 2 of 3 after the LiDAR |
| Z952 | Douglasdale Boulevard SE over Deerfoot Trail SE | 3 | 74 m | 2005 | from LiDAR |
| Z953 | Ramp over Deerfoot Trail SE | 1 | 105 m | 2000 | from LiDAR |
| Z954 | Ramp over Deerfoot Trail SE | 1 | 140 m | 2000 | from LiDAR |
| Z955 | 130 Avenue SE over Deerfoot Trail SE | 1 | 95 m | 2004 | from LiDAR |
| Z956 | McKenzie Towne Boulevard SE over Deerfoot Trail SE | 1 | 91 m | 2004 | from LiDAR |
| Z957 | Ramp over Highway 2 | 1 | 59 m | 2013 | from LiDAR |
| Z958 | Seton Boulevard SE over Deerfoot Trail SE | 2 | 98 m | 2003 | from LiDAR |
| Z959 | 212 Avenue SE over Deerfoot Trail SE | 2 | 110 m | 2019 | from LiDAR |
| Z960 | Deerfoot Trail SE over Bow River | 2 | 236 m | 2002 | from LiDAR |
| Z961 | Dunbow Road over Highway 2 | 1 | 72 m | 2001 | from LiDAR |
| Z962 | Macleod Trail over Highway 2 | 1 | 56 m | 2001 | from LiDAR |
| Z963 | Highway 2A over Highway 2 | 1 | 96 m | 1974 | from LiDAR |
| Z964 | Highway 2 over Sheep River | 2 | 140 m | 1985/1987 | from LiDAR |
| Z965 | Highway 7 East over Highway 2 | 1 | 88 m | 2007 | from LiDAR |
| Z966 | Highway 2 over Highwood River | 1 | 85 m | 1957 | from LiDAR |
| Z967 | Highway 2 over Highwood River | 1 | 91 m | 1997 | from LiDAR |
| Z968 | Highway 2 over Aldersyde Subdivision | 2 | 101 m |  | from LiDAR |
| Z969 | 498 Avenue E over Highway 2 | 1 | 182 m | 2012 | from LiDAR |
| Z970 | Highway 23 over Highway 2 | 1 | 74 m | 1967 | from LiDAR |
| Z971 | Highway 2 over Little Bow River | 2 | 41 m | 1960 | from LiDAR |
| Z972 | Highway 2 over Mosquito Creek | 2 | 26 m | 1959 | from LiDAR |
| Z973 | Township Road 164 over Mosquito Creek | 1 | 27 m | 1988 | from LiDAR |

## Calgary, Trans-Canada (Z974 to Z1017)

Modelled 2026-12-28 from the same scripts: every bridge on, over or within 350 m of Highway 1 and 16 Avenue, to about 85 km east and west of CYYC. 44 sites, 66 decks, all in the `calgary` package. Not yet built or seen in the sim.

- Left out: a weigh scale and the spiral ramp of a parkade (OpenStreetMap calls both bridges), and a path ramp at ground level (way 851681197, beside Z1000).
- The footbridges Z987, Z997, Z1000, Z1001 and Z1010 have long ramps, which the automatic fit misses. Their levels were read off the LiDAR by hand (`tools/plain/along.py`, values in `FIX` in `merge.py`).
- Check first in the sim: the sites with no LiDAR or built after it, and Z993, where the new Bowness Road bridge stands beside the old truss (now a footbridge).

| Code | Bridge | Decks | Longest | Built | Height |
| --- | --- | --- | --- | --- | --- |
| Z974 | Trans-Canada Highway over Bear Hill Road | 1 | 33 m | 1971 | no LiDAR here |
| Z975 | Mînî Thnî Road over Trans-Canada Highway | 1 | 67 m | 1970 | from LiDAR |
| Z976 | Township Road over Trans-Canada Highway | 1 | 67 m | 1970 | from LiDAR |
| Z977 | Kananaskis Trail over Trans-Canada Highway | 1 | 67 m | 1970 | from LiDAR |
| Z978 | Trans-Canada Highway over Kananaskis River | 2 | 82 m | 1957/1970 | from LiDAR |
| Z979 | Trans-Canada Highway over Jumping Pound Creek | 2 | 89 m | 1957/1966 | no LiDAR here |
| Z980 | Jumping Pound Road over Trans-Canada Highway | 1 | 70 m | 1966 | no LiDAR here |
| Z981 | Range Road 42 over Trans-Canada Highway | 1 | 80 m | 1966 | no LiDAR here |
| Z982 | Range Road 33 over Trans-Canada Highway | 1 | 78 m | 1966 | from LiDAR |
| Z983 | Old Banff Coach Road SW over Trans-Canada Highway | 1 | 70 m | 1965 | from LiDAR |
| Z984 | 16 Avenue NW over Valley Ridge Boulevard | 5 | 35 m | 2022 | 1 of 5 after the LiDAR |
| Z985 | 16 Avenue NW ramp at Valley Ridge Boulevard | 1 | 68 m | 2022 | after the LiDAR |
| Z986 | Highway 1X over Trans-Canada Highway | 1 | 84 m | 1970 | from LiDAR |
| Z987 | Footbridge near 16 Avenue NW, Bowness | 1 | 47 m |  | from LiDAR |
| Z988 | Ramp over Na'a Drive SW | 1 | 40 m |  | from LiDAR |
| Z989 | Sarcee Trail SW over 16 Avenue NW | 1 | 62 m | 1963 | from LiDAR |
| Z990 | Sarcee Trail ramps at 16 Avenue NW | 2 | 35 m |  | 1 of 2 after the LiDAR |
| Z991 | Laggan Subdivision over 16 Avenue NW | 1 | 75 m |  | from LiDAR |
| Z992 | 16 Avenue NW over Bow River | 1 | 168 m | 1958 | from LiDAR |
| Z993 | Bowness Road NW over Bow River | 2 | 119 m | 1911 | from LiDAR |
| Z994 | 16 Avenue NW over Bowness Road NW | 1 | 61 m | 1960 | from LiDAR |
| Z995 | 16 Avenue NW over Shaganappi Trail NW | 1 | 31 m | 1960 | from LiDAR |
| Z996 | University Boulevard NW over 16 Avenue NW | 1 | 110 m | 2006 | from LiDAR |
| Z997 | Stadium Pedestrian Bridge over 16 Avenue NW | 2 | 64 m |  | from LiDAR |
| Z998 | 16 Avenue NW over University Drive NW | 1 | 65 m | 1959 | from LiDAR |
| Z999 | 16 Avenue NW over Crowchild Trail NW | 1 | 52 m | 1966 | from LiDAR |
| Z1000 | 16 Avenue Overpass, North Hill | 1 | 165 m |  | from LiDAR |
| Z1001 | Footbridge over 16 Avenue NW | 1 | 172 m |  | from LiDAR |
| Z1002 | 16 Avenue NW over 14 Street NW | 2 | 57 m | 1980 | from LiDAR |
| Z1003 | 16 Avenue NE over Barlow Trail NE | 2 | 55 m | 1978 | from LiDAR |
| Z1004 | Sunridge Way NE over a ramp | 1 | 35 m |  | after the LiDAR |
| Z1005 | 36 Street NE over 16 Avenue NE | 5 | 96 m | 1983 | from LiDAR |
| Z1006 | 52 Street NE over 16 Avenue NE | 2 | 88 m | 1980 | from LiDAR |
| Z1007 | Trans-Canada Highway over Three Hills Subdivision | 2 | 56 m | 1973 | from LiDAR |
| Z1008 | Harry Boothman Bridge over Bow River | 1 | 134 m |  | from LiDAR |
| Z1009 | Crowchild Trail NW over University Drive NW | 1 | 92 m | 1997 | from LiDAR |
| Z1010 | Footbridge over CTrain Red Line, SAIT | 1 | 91 m |  | from LiDAR |
| Z1011 | 14 Avenue NW over 14 Street NW | 3 | 56 m | 1958 | from LiDAR |
| Z1012 | Lac des Arcs Drive over Trans-Canada Highway | 1 | 73 m | 1970 | from LiDAR |
| Z1013 | Trans-Canada Highway over Chestermere Boulevard | 3 | 48 m | 1970 | from LiDAR |
| Z1014 | Drumheller Subdivision over Trans-Canada Highway | 1 | 105 m |  | from LiDAR |
| Z1015 | Highway 9 over Trans-Canada Highway | 1 | 114 m | 2008 | from LiDAR |
| Z1016 | Trans-Canada Highway over creek | 2 | 34 m | 2019 | no LiDAR here |
| Z1017 | Range Road 262 over a canal | 1 | 47 m |  | no LiDAR here |

## Calgary, the Bow and the Elbow (Z1018 to Z1054)

Modelled 2026-12-28: every bridge over the two rivers in the city limits that wasn't already built. 37 sites, 51 decks, in the `calgary` package. Not yet built or seen in the sim. `tools/plain/fetch_river.py` takes the bridges near the river's centreline; `merge.py` there now holds this batch's settings (the Trans-Canada's are in commit be2ec7f).

- Not built: the five downtown landmarks, which the sim already has. See the table at the end of this section.
- Left out: the Green Line LRT bridges, still under construction. Bridges over side channels that don't cross the main river are not covered.
- Check first in the sim: Z1031 (the 9 Avenue bridge was replaced; a plain deck stands in for it), Z1037 (new CTrain track), Z1042, and the long ramps and viaducts Z1023, Z1024, Z1025, Z1052 and Z1053, whose levels were read by hand.

| Code | Bridge | Decks | Longest | Built | Height |
| --- | --- | --- | --- | --- | --- |
| Z1018 | 85 Street NW over Bow River | 1 | 130 m | 1963 | from LiDAR |
| Z1019 | CPKC Laggan Subdivision over Bow River | 2 | 74 m |  | from LiDAR |
| Z1020 | Prince's Island Bridge over Bow River | 1 | 189 m |  | from LiDAR |
| Z1021 | Crowchild Trail SW over Bow River | 2 | 314 m | 1967 | from LiDAR |
| Z1022 | 14 Street NW over Bow River | 1 | 152 m | 1954 | from LiDAR |
| Z1023 | CTrain Red Line over Bow River | 2 | 297 m |  | from LiDAR |
| Z1024 | Memorial Drive ramp over Bow River | 1 | 430 m | 1981 | from LiDAR |
| Z1025 | 5 Avenue SE and CTrain Blue Line over Bow River | 3 | 555 m | 1972 | from LiDAR |
| Z1026 | Footbridge over Elbow River | 1 | 75 m |  | from LiDAR |
| Z1027 | 1 Street SE over Elbow River | 1 | 60 m | 1967 | from LiDAR |
| Z1028 | Footbridge over Elbow River | 1 | 50 m |  | from LiDAR |
| Z1029 | Service road over Elbow River | 1 | 59 m | 1982 | from LiDAR |
| Z1030 | MacDonald Avenue SE over Elbow River | 1 | 45 m | 1910 | from LiDAR |
| Z1031 | 9 Avenue SE and CPKC Railway over Elbow River | 5 | 65 m |  | partly after the LiDAR |
| Z1032 | Elbow River Traverse | 1 | 73 m |  | from LiDAR |
| Z1033 | 12 Street SE over Bow River | 1 | 170 m | 1908 | from LiDAR |
| Z1034 | 17 Avenue SE over Bow River | 2 | 150 m | 1964 | from LiDAR |
| Z1035 | 4 Street SW over Elbow River | 1 | 86 m | 1915 | from LiDAR |
| Z1036 | 25 Avenue SW over Elbow River | 1 | 83 m | 1961 | from LiDAR |
| Z1037 | Macleod Trail SE and CTrain over Elbow River | 3 | 130 m | 1968 | partly after the LiDAR |
| Z1038 | Stampede Trail SE over Elbow River | 1 | 65 m | 1979 | from LiDAR |
| Z1039 | Service road over Elbow River | 1 | 51 m |  | from LiDAR |
| Z1040 | Service road over Elbow River | 1 | 68 m |  | from LiDAR |
| Z1041 | Highway 8 over Elbow River | 1 | 82 m | 2021 | from LiDAR |
| Z1042 | Highway 8 over Elbow River | 1 | 82 m | 2021 | partly after the LiDAR |
| Z1043 | Riverdale Bridge over Elbow River | 1 | 65 m |  | from LiDAR |
| Z1044 | Elbow Drive SW over Elbow River | 1 | 67 m | 1955 | from LiDAR |
| Z1045 | Rideau Bridge over Elbow River | 1 | 66 m |  | from LiDAR |
| Z1046 | Sandy Beach Bridge over Elbow River | 1 | 72 m |  | from LiDAR |
| Z1047 | Glenmore Trail SW over Elbow River | 3 | 98 m | 2006/2008 | from LiDAR |
| Z1048 | Footbridge over Elbow River | 1 | 274 m |  | from LiDAR |
| Z1049 | Calgary Industrial Line over Bow River | 1 | 166 m |  | from LiDAR |
| Z1050 | Rotary/Mattamy Greenway over Elbow River | 1 | 82 m |  | from LiDAR |
| Z1051 | Glenmore Trail SE over Bow River | 2 | 244 m | 1969/2008 | from LiDAR |
| Z1052 | Eric Harvie Bridge over Bow River | 1 | 120 m |  | from LiDAR |
| Z1053 | Sue Higgins Pedestrian Bridge over Bow River | 1 | 128 m |  | from LiDAR |
| Z1054 | Fish Creek Park Bridge 14 over Bow River | 1 | 118 m | 1993 | from LiDAR |

### Deliberately not modelled: downtown Calgary's landmark bridges

The sim's photogrammetry already draws all five, with open trusses and arches, so a model of ours would replace something good (William, 2026-12-29). Do not add them. They have no codes. Positions are from OpenStreetMap; [pictures from the sim](in-sim/review/calgary-landmarks.jpg).

| Bridge | Position | In the sim, 2026-12-29 |
| --- | --- | --- |
| Louise Bridge (10 Street) | 51.0510, -114.0848 | Good: arches, railings, lamp posts |
| Peace Bridge | 51.0539, -114.0789 | Seen from far off only: right shape, but the red lattice looks mostly white |
| Centre Street Bridge | 51.0529, -114.0625 | Seen from far off only: the arches look right |
| Reconciliation Bridge (was Langevin) | 51.0499, -114.0523 | Very good: both steel trusses open |
| George C. King Bridge | 51.0483, -114.0469 | Good: arch and deck clear |
