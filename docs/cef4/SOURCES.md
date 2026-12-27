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

The C1 beacon's data is from `airport-canada-historic-navaids` (its notes credit PilotNav). No second source was found on the web, and none for a published approach.
