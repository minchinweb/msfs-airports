# CEF4 / Airdrie: sources (collected 2026-12-27)

| File | Source | Rights and notes |
|---|---|---|
| `reference/stock-msfs24.json` | `tools/sim_airport.py CEF4` (Little Navmap, loaded 2025-11-22) | The sim's own airport: 12/30, 16 stands, taxiways. The generator reads it |
| `reference/wikipedia-airdrie-aerodrome.wikitext` | https://en.wikipedia.org/wiki/Airdrie_Aerodrome | CC BY-SA. Has the runway table of about 1942: 16/34, 10/28 and 4/22, each 2,975 x 100 ft, hard surface (Pilot's Handbook of Aerodromes, vol. 2, p. 80) |
| `reference/ourairports-runways.csv` | https://ourairports.com/data/ | Public domain. The three old runways, closed. Shape right, but drawn about 250 m too far south |
| `reference/bcm-calgary-area-bcatp-facilities.pdf` | https://www.bombercommandmuseumarchives.ca/s,calgaryareabcatpfacilities.pdf | W. J. Cameron, 2018. Page 24: history, aerial. Copyright theirs; reference only |
| `reference/airdrieflyingclub-brief-history.htm` | https://web.archive.org/web/20070928150302/http://www.airdrieflyingclub.ca/story02.htm | T. McTavish. History 1940 to 2005; 12/30 opened in 2002. Reference only |
| `reference/airdrieflyingclub-cef4.htm` | https://web.archive.org/web/20071011052218/http://www.airdrieflyingclub.ca/cef4.htm | Canada Flight Supplement data as of 2007: 5000 x 100 ft asphalt, right-hand circuits on 30, no beacon |
| `reference/osm-overpass.json`, `osm-masts-24km.json` | Overpass API | OpenStreetMap contributors, ODbL |
| `esri/` (not in git) | `fetch_esri.py` | Esri World Imagery, for measuring only |
| `lidar/` (not in git) | `fetch_lidar.py` | Natural Resources Canada, HRDEM Calgary East 2020, 1 m ground heights. Open Government Licence - Canada. The runway profiles (`GROUND` in `gen_cef4.py`) |

## RCAF.info pages (`reference/`)

| File | Source | Rights and notes |
|---|---|---|
| `rcaf-aerodrome-manual-c1942-airdrie.jpg` | https://rcaf.info/rcaf-stations/alberta-rcaf-stations/rcaf-station-calgary-municipal/relief-landing-field-airdrie/ | RCAF Pilots Manual of Aerodromes and Seaplane Bases, c. 1942. Plan with the hangar and tower; "All hard surfaced" |
| `on-track-1978-airdrie-1.jpg`, `-2.jpg` | same page | On Track...the Pilot's Air Travel Guide, 1978; reference only. "Runways asphalt", C1, circuits, lights, an air photo |

## `building-photos/`

| File | Source | Rights and notes |
|---|---|---|
| `bcm-hangar-and-tower-1960s.jpg` | https://www.bombercommandmuseumarchives.ca/bcatpcalgary.html | Courtesy Richard Brown; reference only. The best view of the hangar and its tower |
| `militarybruce-1944-hangar-doors-bert-sharp.jpg` | https://militarybruce.com/abandoned-canadian-military-bases/abandoned-bases/alberta/ | Bert Sharp, November 1944, Simonsen collection; reference only |
| `militarybruce-2004-*.jpg` | same page | Bruce Forsyth, July 2004; reference only. Hangar, huts, taxiway, the broken old runway |
| `simonsen-*.jpg` | https://bcatp.wordpress.com/category/royal-air-force-relief-field-airdrie/ (part 4) | C. W. Simonsen's history of the field, with Bert Sharp's and Gwen Conroy's pictures; reference only. The 1942 site map names every building; the survey map and the 1940 bomb building blueprint give positions; the 1944 view down the ramp shows the hangar, tower and huts. Most are the larger copies from https://bcatp.wordpress.com/wp-content/uploads/2023/01/raf-relief-field-airdrie-4.pdf |
| `militarybruce-2013-aerial.jpg` | same page | Google; reference only |
| `commons-airdrie-airport-overview.jpg` | https://commons.wikimedia.org/wiki/File:Airdrie_Airport_Alberta_Canada.jpg | WikiPedant, CC BY-SA 4.0 (reduced) |
| `commons-airdrie-airport-2829291896.jpg`, `commons-prarie-airport-2828453699.jpg` | Wikimedia Commons, `File:Airdrie Airport (2829291896).jpg` and `File:Prarie Airport (2828453699).jpg` | CC BY-SA 2.0, from Flickr |
| `mapillary-1300619957161951-north-hangars.jpg` | https://www.mapillary.com/app/?pKey=1300619957161951 | Mapillary, February 2023, CC BY-SA 4.0. The modern hangars from Township Road 270. That road is the only street-level coverage found |

Looked at without finding an aerial or a picture of C1's mast: the four Simonsen PDFs, Wikimedia Commons. The University of Calgary has a 1973 aerial of the town of Airdrie (CU1124466; its site refused the download).

The C1 beacon's data is from `airport-canada-historic-navaids` (its notes credit PilotNav). No second source was found on the web, and none for a published approach.
