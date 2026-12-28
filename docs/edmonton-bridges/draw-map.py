"""Draw a simplified map of the Edmonton bridge lists.

Writes edmonton-bridges-map.png beside this script. Positions match
docs/edmonton-bridges/bridges.md, freeway-bridges.md, and lrt.md.
Centres are approximate.
Light-rail track comes from lrt-tracks.json.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).with_name("edmonton-bridges-map.png")

BG = (244, 241, 234)
PANEL = (255, 255, 255)
INK = (28, 28, 28)
MUTED = (90, 86, 80)
LINE = (118, 114, 108)
RIVER_COLOR = (47, 107, 168)
RIVER_DOT = (23, 78, 138)
FREEWAY_DOT = (140, 88, 22)
SKIP = (168, 52, 40)
FRAME = (196, 190, 180)
AIRPORT = (18, 18, 18)
HALO = (255, 255, 255)
INSET_FRAME = (168, 52, 40)
LRT_OPEN = (12, 110, 78)
LRT_BRIDGE = (6, 78, 56)
LRT_BUILD = (176, 96, 18)
LRT_FUTURE = (78, 84, 130)
LRT_TUNNEL = (176, 182, 174)

# Regional frame. North is up.
LON0, LON1 = -114.30, -113.02
LAT0, LAT1 = 53.16, 53.90

# Downtown, the Davies viaduct, and the Yellowhead interchanges beside City Centre.
IN_LON0, IN_LON1 = -113.70, -113.30
IN_LAT0, IN_LAT1 = 53.478, 53.595

AIRPORTS = [
    ("CYXD", "City Centre", 53.572, -113.520, "s"),
    ("CYED", "Namao", 53.669, -113.476, "e"),
    ("CYEG", "International", 53.310, -113.580, "e"),
    ("CZVL", "Villeneuve", 53.668, -113.854, "e"),
    ("CFB6", "Josephburg", 53.728, -113.087, "w"),
    ("CEZ3", "Cooking Lake", 53.428, -113.116, "nw"),
]

# code, name, lat, lon, estimated
RIVER = [
    ("R297", "Devon Bridge", 53.370, -113.752, False),
    ("R298", "Travis Jordan Memorial", 53.460, -113.615, False),
    ("R299", "Brett Ryan Memorial", 53.460, -113.615, False),
    ("R300", "Terwillegar Park Footbridge", 53.481, -113.598, False),
    ("R301", "Fort Edmonton Footbridge", 53.495, -113.590, False),
    ("R302", "Quesnell Bridge", 53.507, -113.567, False),
    ("R303", "Hawrelak Park Footbridge", 53.523, -113.547, False),
    ("R304", "Groat Bridge", 53.537, -113.539, False),
    ("R305", "Dudley B. Menzies", 53.531, -113.512, False),
    ("R306", "High Level Bridge", 53.531, -113.511, False),
    ("R307", "Walterdale Bridge", 53.529, -113.502, False),
    ("R308", "James MacDonald", 53.536, -113.488, False),
    ("R309", "Low Level Bridge", 53.538, -113.487, False),
    ("R310", "Tawatinâ Bridge", 53.5401, -113.4772, False),
    ("R311", "Dawson Bridge", 53.549, -113.467, False),
    ("R312", "Capilano Bridge", 53.556, -113.439, False),
    ("R313", "Capilano Footbridge", 53.563, -113.419, False),
    ("R314", "Ainsworth Dyer Footbridge", 53.554, -113.398, False),
    ("R315", "Rundle Park Footbridge", 53.563, -113.379, False),
    ("R316", "Beverly Bridge", 53.571, -113.373, False),
    ("R317", "Clover Bar Bridge", 53.572, -113.372, False),
    ("R318", "Clover Bar Railway", 53.573, -113.372, False),
    ("R319", "Henday northeast river", 53.608, -113.354, False),
    ("R320", "Beaver Hills Bridge", 53.628, -113.322, False),
    ("R321", "Highway 15, Fort Saskatchewan", 53.706, -113.235, False),
    ("R322", "CN west of Scotford", 53.761, -113.171, False),
]

FREEWAY = [
    ("Q94", "QE2 / 50 Ave and Black Gold", 53.261, -113.563, False),
    ("Q98", "QE2 / Leduc rail line", 53.380, -113.520, False),
    ("H27", "Henday / Calgary Trail", 53.437, -113.491, False),
    ("H28", "Blackmud Creek arches", 53.4348, -113.5134, False),
    ("H29", "Henday at 111 Street", 53.435, -113.514, False),
    ("H30", "Whitemud Creek arch", 53.4286, -113.5630, False),
    ("H33", "Henday / Wedgewood Creek", 53.471, -113.647, False),
    ("H36", "Henday / Whitemud west", 53.512, -113.659, False),
    ("H38", "Henday / Stony Plain Road", 53.540, -113.659, False),
    ("H39", "Henday / Yellowhead west", 53.574, -113.662, False),
    ("Y67", "Yellowhead / 178 Street", 53.572, -113.631, False),
    ("H41", "Henday / 137 Avenue", 53.601, -113.630, False),
    ("H43", "North Henday / Campbell Road", 53.633, -113.566, False),
    ("H47", "Manning / Henday", 53.631, -113.381, False),
    ("H50", "Henday / Yellowhead east", 53.568, -113.345, False),
    ("Y83", "Yellowhead at Broadmoor", 53.570, -113.333, False),
    ("Y85", "Yellowhead / Clover Bar Road", 53.570, -113.271, False),
    ("H54", "Highway 14 / Henday", 53.449, -113.336, False),
    ("H52", "Henday / Sherwood Park Fwy", 53.513, -113.344, False),
    ("S106", "SPF / Argyll Road", 53.5160, -113.4311, False),
    ("W343", "Whitemud / 17 Street", 53.482, -113.364, False),
    ("W339", "Whitemud / Rainbow Valley", 53.483, -113.555, False),
    ("H45", "Henday / 97 Street", 53.6469, -113.4912, False),
    ("Q96", "QE2 / Airport Road", 53.3088, -113.5489, False),
]

# Short cross-road text drawn next to the code on the map.
CROSS = {
    "Q94": "50 Ave / Black Gold",
    "Q98": "Blackmud Ck",
    "H33": "Wedgewood Ck",
    "Y67": "178 St",
    "H41": "137 Ave",
    "H43": "Campbell Rd",
    "Y85": "Clover Bar Rd",
    "S106": "Argyll Rd",
    "W343": "17 St",
    "W339": "Rainbow Valley",
    "H45": "97 St",
    "Q96": "Airport Rd",
}

SKIPPED = [
    ("Y70", "Yellowhead / 156 Street", 53.5789, -113.5907, False),
    ("Y71", "Yellowhead / St. Albert Trail", 53.5811, -113.5570, False),
    ("Y75", "Yellowhead / 97 Street", 53.5814, -113.4921, False),
    ("Y76", "Yellowhead / 82 Street", 53.5822, -113.4673, False),
    ("Y77", "Yellowhead / Wayne Gretzky", 53.5806, -113.4530, False),
    ("Y79", "Yellowhead / 50 Street", 53.5824, -113.4183, False),
    ("Y81", "Yellowhead / Victoria Trail", 53.5748, -113.3836, False),
    ("Y66", "184 Street over CN", 53.5699, -113.6401, False),
    ("Y69", "CN at 164 Street", 53.5760, -113.6044, False),
    ("Y72", "Yellowhead / 127 Street", 53.5809, -113.5413, False),
    ("Y73", "CN at 121 Street", 53.5807, -113.5306, False),
    ("Y74", "Yellowhead / 118 Street", 53.5806, -113.5179, False),
    ("Y78", "Yellowhead / Santa Rosa", 53.5784, -113.4490, False),
    ("Y80", "CN over 50 Street", 53.5835, -113.4183, False),
    ("Z124", "Mill Creek trestle", 53.512, -113.470, False),
    ("Y68", "Yellowhead / 170 Street", 53.5733, -113.6153, False),
    ("Y65", "Yellowhead / 184 Street", 53.5727, -113.6392, False),
    ("G347", "Groat Road / Victoria Park Road", 53.539926, -113.538096, False),
    ("G117", "102 Avenue at Groat Road", 53.5430, -113.5403, False),
    ("Z125", "Wellington Bridge", 53.5431, -113.5481, False),
    ("G118", "Stony Plain Road at Groat", 53.5479, -113.5459, False),
    ("G119", "107 Avenue at Groat Road", 53.5510, -113.5498, False),
    ("C121", "Ada Boulevard", 53.5602, -113.4427, False),
    ("C122", "112 Avenue at Capilano", 53.5629, -113.4465, False),
    ("C123", "Grant Moellmann Bridge", 53.5754, -113.4530, False),
    ("H31", "Terwillegar Drive / Henday", 53.4442, -113.6002, False),
    ("W334", "Whitemud / 170 Street", 53.5122, -113.6153, False),
    ("W335", "Whitemud / 159 Street", 53.5119, -113.5967, False),
    ("W336", "Whitemud / 156 Street", 53.5121, -113.5904, False),
    ("W337", "Fox Drive, Campbell Bridge", 53.5032, -113.5610, False),
    ("W338", "Whitemud / 53 Avenue", 53.4904, -113.5720, False),
    ("W340", "Whitemud / Calgary Trail", 53.4804, -113.4938, False),
    ("W341", "Whitemud / 66 Street", 53.4852, -113.4427, False),
    ("W342", "Whitemud / 50 Street", 53.4873, -113.4182, False),
    ("H32", "Henday / 184 Street", 53.4666, -113.6311, False),
    ("H34", "Henday / Lessard Road", 53.4800, -113.6584, False),
    ("H35", "Henday / Callingwood Road", 53.4943, -113.6591, False),
    ("H37", "Henday / 87 Avenue", 53.5228, -113.6592, False),
    ("H40", "Henday / Ray Gibbon Drive", 53.5914, -113.6462, False),
    ("H348", "Henday / 170 Street", 53.6089, -113.6150, False),
    ("H42", "Henday / St. Albert Trail", 53.6169, -113.6004, False),
    ("H44", "Henday / 127 Street", 53.6390, -113.5453, False),
    ("H48", "Henday / 153 Avenue", 53.6173, -113.3593, False),
    ("H49", "Henday / 130 Avenue", 53.5873, -113.3453, False),
    ("H51", "Henday / Baseline Road", 53.5404, -113.3426, False),
    ("H55", "Henday / 17 Street", 53.4385, -113.3691, False),
    ("H56", "Henday / 50 Street", 53.4356, -113.4180, False),
    ("H57", "Henday / 91 Street", 53.4375, -113.4668, False),
    ("H281", "Henday / 34 Avenue", 53.4652, -113.3448, False),
    ("H282", "Henday / Petroleum Way", 53.5589, -113.3446, False),
    ("H283", "Henday / 34 Street", 53.4352, -113.3943, False),
    ("L113", "Highway 14 / Highway 21", 53.4468, -113.2461, False),
    ("Y86", "Highway 16 / Highway 21", 53.5702, -113.2461, False),
    ("Q97", "Highway 2 / Highway 19", 53.3379, -113.5489, False),
    ("Q100", "Highway 2 / Ellerslie Road", 53.4248, -113.4931, False),
    ("Q101", "Highway 2 / 23 Avenue", 53.4535, -113.4922, False),
    ("Q396", "Calgary Trail / 19 Avenue flyover", 53.4497, -113.4927, False),
    ("S105", "Sherwood Park Fwy / 50 Street", 53.5143, -113.4185, False),
    ("S344", "CPKC over Sherwood Park Fwy", 53.51481, -113.42482, False),
    ("S345", "Sherwood Park Fwy / 34 St and CN", 53.51713, -113.39010, False),
    ("Z126", "50 Street rail overpass", 53.5181, -113.4184, False),
    ("H350", "Henday / 82 Street", 53.6470, -113.4674, False),
    ("W379", "Whitemud / 184 Street footbridge", 53.5122, -113.6392, False),
    ("W380", "Whitemud / Arrowhead footbridge", 53.5121, -113.6210, False),
    ("W381", "Whitemud / 167 Street footbridge", 53.5121, -113.6104, False),
    ("W382", "Whitemud / 163 Street footbridge", 53.5120, -113.6036, False),
    ("W383", "Whitemud / 149 Street ramp", 53.5123, -113.5792, False),
    ("W384", "Whitemud / Laurier footbridge", 53.5106, -113.5688, False),
    ("W385", "Whitemud / Terwillegar Drive", 53.4825, -113.5703, False),
    ("W386", "Whitemud / 122 Street", 53.4831, -113.5412, False),
    ("W387", "Whitemud / 45 Avenue footbridge", 53.4831, -113.5239, False),
    ("W388", "Whitemud / 111 Street", 53.4828, -113.5167, False),
    ("W389", "Whitemud / 106 Street", 53.4812, -113.5043, False),
    ("W390", "Whitemud / 99 Street", 53.4804, -113.4861, False),
    ("W391", "Whitemud / 97 Street", 53.4809, -113.4794, False),
    ("W392", "Whitemud / 91 Street", 53.4829, -113.4669, False),
    ("W393", "Whitemud / 86 Street", 53.4849, -113.4533, False),
    ("W394", "Whitemud / 34 Street", 53.4872, -113.3938, False),
    ("W395", "Whitemud / CPKC railway", 53.4804, -113.4907, False),
    ("B378", "Cement Plant (VCCMT)", 53.5800, -113.6010, False),
    ("H46", "Henday / 66 Street", 53.6465, -113.4390, False),
    ("H53", "Henday / Whitemud east", 53.4829, -113.3427, False),
    ("C120", "Capilano Drive / 106 Avenue", 53.5493, -113.4387, False),
    ("Y84", "Highway 16 / Sherwood Drive", 53.5703, -113.2954, False),
    ("Y87", "Highway 16 / Highway 824", 53.5700, -113.1479, False),
    ("Q99", "Highway 2 / 41 Avenue SW", 53.3963, -113.5122, False),
    ("A111", "Highway 16A / Winterburn Rd", 53.5412, -113.6887, False),
    ("Y64", "Highway 16 / Winterburn Road", 53.5703, -113.6891, False),
    ("Y63", "Highway 16 / Highway 60", 53.5699, -113.7633, False),
    ("A110", "Highway 16A / Highway 60", 53.5413, -113.7626, False),
    ("Y62", "Highway 16 / Highway 44", 53.5703, -113.8091, False),
    ("A109", "Highway 16A rail crossing", 53.5434, -113.8347, False),
    ("Y61", "Highway 16 / Century Road", 53.5698, -113.8854, False),
    ("Y60", "Highway 16 / Jennifer Heil Way", 53.5696, -113.9338, False),
    ("Y59", "Highway 16 / Highway 779", 53.5696, -114.0003, False),
    ("A108", "Highway 16A / Highway 779", 53.5413, -114.0019, False),
    ("Y58", "Highway 16 / Highway 43", 53.5702, -114.2214, False),
    ("Q102", "Highway 2 / Highway 37", 53.7162, -113.6400, False),
    ("Q346", "Highway 37 / Sturgeon River", 53.7159, -113.5533, False),
    ("M112", "Highway 15 / 99 Avenue", 53.7022, -113.2270, False),
    ("Q95", "Highway 2 / Highway 2A", 53.2648, -113.5638, False),
    ("Q93", "Highway 2 / Black Gold Drive", 53.2579, -113.5618, False),
    ("D115", "Highway 28 / Highway 28A", 53.8443, -113.3220, False),
    ("D114", "Highway 28 / 195 Avenue", 53.6579, -113.4986, False),
    ("S104", "SPF / 82 Ave and Argyll Rd", 53.5180, -113.4735, False),
    ("G116", "Groat Road / Hawrelak access", 53.5322, -113.5383, False),
    ("S107", "Sherwood Park Fwy / 17 Street", 53.5172, -113.3691, False),
    ("Y82", "Yellowhead / 17 Street", 53.5700, -113.3631, False),
    ("W333", "Whitemud / 178 Street", 53.5121, -113.6300, False),
    ("Q349", "Highway 2 / CN Morinville", 53.7965, -113.6612, False),
    ("Q103", "Highway 2 / Highway 642", 53.8018, -113.6612, False),
    ("Q92", "Highway 2 / Township Rd 490", 53.1922, -113.5982, False),
    # North side, from the Alberta list (2026-12-25)
    ("M351", "Highway 15 over CN", 53.6529, -113.3808, False),
    ("M352", "CN over Highway 15", 53.7107, -113.2422, False),
    ("Q353", "CN over Highway 37", 53.7149, -113.5580, False),
    ("D354", "CN over Highway 28A, Gibbons", 53.8376, -113.3221, False),
    ("L355", "Highway 21 over CP", 53.6046, -113.2456, False),
    ("L416", "CN over Highway 21", 53.5655, -113.2468, False),
    ("Z417", "CN over Range Road 225", 53.5540, -113.2225, False),
    ("Z418", "CN over Township Road 530", 53.5415, -113.1314, False),
    ("Z419", "Main Street, Ardrossan", 53.5528, -113.1407, False),
    ("Y420", "CN over Highway 16, Bremner", 53.5705, -113.2561, False),
    ("Z421", "CN yard over 97 Street", 53.5836, -113.4920, False),
    ("Z422", "Range Road 231 over CN", 53.5745, -113.2686, False),
    ("Z423", "Range Road 224 over CN", 53.5555, -113.1970, False),
    ("Z424", "Baseline Road over CN", 53.5411, -113.3803, False),
    ("Z425", "CN bridge east of Fort Saskatchewan", 53.7659, -113.0730, False),
    ("M427", "Highway 15 and CN over Beaverhill Creek", 53.6825, -112.5850, False),
    ("Z428", "CN over Irvine Creek", 53.3717, -113.2867, False),
    ("Z429", "CN bridge northwest of Camrose", 53.0712, -112.8644, False),
    ("Z430", "CN bridge north of Camrose", 53.0604, -112.8363, False),
    ("Z431", "CN over 48 Avenue, Camrose", 53.0180, -112.8122, False),
    ("Z432", "CN over 50 Street, Camrose", 53.0077, -112.8221, False),
    ("Z433", "Camrose Drive over CN, and the CN trestle", 52.9985, -112.8327, False),
    ("Z434", "CN over Stoney Creek, Camrose 1", 52.9900, -112.8371, False),
    ("Z435", "CN over Stoney Creek, Camrose 2", 52.9864, -112.8392, False),
    ("Z436", "CN over Stoney Creek, Camrose 3", 52.9718, -112.8499, False),
    ("Z437", "CN over Stoney Creek, Camrose 4", 52.9658, -112.8563, False),
    ("Z438", "CN over Stoney Creek, Camrose 5", 52.9597, -112.8586, False),
    ("Z439", "CN over Stoney Creek, Camrose 6", 52.9560, -112.8642, False),
    ("Z440", "CPKC bridge at Gwynne, west", 52.9866, -113.2186, False),
    ("Z441", "CPKC bridge at Gwynne, east", 52.9856, -113.2088, False),
    ("Z442", "Highway 13 over CPKC, Bittern Lake", 53.0058, -113.0679, False),
    ("Z443", "CPKC over 63 Avenue", 53.4999, -113.4914, False),
    ("Z444", "CPKC over 13 Avenue", 53.4414, -113.4862, False),
    ("Z445", "CPKC over Blackmud Creek", 53.3796, -113.5192, False),
    ("Z446", "CPKC over Pipestone Creek, Millet", 53.0792, -113.4655, False),
    ("Z447", "CPKC over Bigstone Creek", 53.0385, -113.4357, False),
    ("Z448", "Highway 13 over CPKC, Wetaskiwin", 52.9889, -113.3815, False),
    ("Z449", "CPKC over Whitemud Creek", 53.2577, -113.6498, False),
    ("Z450", "CPKC bridge east of Calmar", 53.2577, -113.6679, False),
    ("Z451", "CPKC over Conjuring Creek", 53.2575, -113.8277, False),
    ("Z452", "CPKC bridge west of Calmar", 53.2575, -113.8361, False),
    ("Z454", "Former railway bridge at Sunnybrook Creek", 53.1828, -114.2396, False),
    ("Z455", "Former railway bridge near Breton", 53.1555, -114.4103, False),
    ("Z456", "CN over 127 Street", 53.5836, -113.5412, False),
    ("Z457", "CN over St. Albert Trail", 53.5836, -113.5589, False),
    ("H458", "CN over Anthony Henday Drive", 53.5652, -113.6606, False),
    ("Z459", "Highway 770 over CN, Carvel", 53.5298, -114.2193, False),
    ("Z460", "CN over Mink Creek", 53.5265, -114.3626, False),
    ("Z461", "CN bridge at Wabamun, east", 53.5533, -114.4512, False),
    ("Z462", "CN bridge at Wabamun, west", 53.5552, -114.4539, False),
    ("Z463", "CN at 51 Avenue, Wabamun", 53.5567, -114.4848, False),
    ("Z464", "CN Sundance Spur bridge", 53.4948, -114.5326, False),
    ("Z465", "Highway 759 over CN, Seba Beach", 53.5777, -114.7386, False),
    ("Z466", "CN over the Sturgeon River, Villeneuve", 53.6576, -113.7618, False),
    ("Z467", "CN bridge in St. Albert", 53.6128, -113.6422, False),
    ("Z468", "Baseline Road over CPKC", 53.5412, -113.3734, False),
    ("Z469", "CN over Township Road 542A", 53.6706, -113.5707, False),
    ("Z470", "CN trestle west of Crozier Avenue", 53.6842, -113.5409, False),
    ("Z471", "CN over Crozier Avenue", 53.6870, -113.5330, False),
    ("Z472", "CN over the Sturgeon River, Trestle Ridge", 53.7014, -113.5367, False),
    ("Z473", "CPKC over Pointe-aux-Pins Creek", 53.6163, -113.2302, False),
    ("Z474", "CPKC over Ross Creek", 53.6768, -113.1313, False),
    ("Z475", "CN industrial spur bridge, Fort Saskatchewan", 53.7164, -113.1891, False),
    ("Z476", "CN over the Sturgeon River, Gibbons", 53.8510, -113.3014, False),
    ("Z477", "CN over Township Road 564", 53.8618, -113.3048, False),
    ("Z478", "CN over the Redwater River, south", 53.9775, -113.1223, False),
    ("Z479", "CN over the Redwater River, north", 53.9802, -113.1229, False),
    ("Z480", "CN Athabasca Spur bridge", 53.8739, -113.6384, False),
    ("Z481", "CN bridge near Bruderheim, east", 53.7683, -112.8140, False),
    ("Z482", "CN bridge near Bruderheim, west", 53.7711, -112.8214, False),
    ("Z483", "Highway 43 over CN, Onoway", 53.7027, -114.2222, False),
    ("Z484", "CN bridge east of Onoway, west", 53.7087, -114.0429, False),
    ("Z485", "CN over Kilini Creek", 53.6994, -114.1233, False),
    ("Z486", "CN over the Sturgeon River, Gunn", 53.7171, -114.2834, False),
    ("Z487", "CN bridge east of Onoway, east", 53.7081, -113.9719, False),
    ("Z488", "CN bridge west of Onoway", 53.7040, -114.2421, False),
    ("Z489", "CN bridge beside Highway 43, Cherhill", 53.8249, -114.7110, False),
    ("Z490", "CN over the Pembina River, Sangudo", 53.8882, -114.9159, False),
    ("Z491", "CN trestle west of Sangudo 1", 53.8874, -114.9277, False),
    ("Z492", "CN trestle west of Sangudo 2", 53.8880, -114.9355, False),
    ("Z493", "CN bridge west of Sangudo 3", 53.8876, -114.9486, False),
    ("Z494", "CN bridge west of Sangudo 4", 53.8863, -114.9641, False),
    ("Z495", "CN bridge west of Sangudo 5", 53.8879, -114.9731, False),
    ("Z496", "Rochfort Bridge", 53.9039, -115.0205, False),
    ("Z497", "CN trestle east of Mayerthorpe", 53.9375, -115.0777, False),
    ("Z498", "CN over Range Road 83, Mayerthorpe", 53.9476, -115.1175, False),
    ("Z499", "CN over the Little Paddle River, Mayerthorpe", 53.9598, -115.1508, False),
    ("Z500", "CN bridge northwest of Mayerthorpe", 54.0213, -115.2477, False),
    ("Z501", "CN trestle over Highway 16, Magnolia", 53.5920, -114.8585, False),
    ("Z502", "CN bridge east of Entwistle", 53.5996, -114.9561, False),
    ("Z503", "CN over the Pembina River, Entwistle", 53.5929, -115.0022, False),
    ("Z504", "CN bridge at Lakeshore Road", 53.5730, -114.6193, False),
    ("Z505", "CN bridge west of Wildwood", 53.6055, -115.2703, False),
    ("Z506", "Highway 16A over CN, Entwistle", 53.5913, -114.9901, False),
    ("Z507", "Range Road 75A over CN, Evansburg", 53.5949, -115.0214, False),
    ("D356", "Highway 643 / Sturgeon River", 53.8329, -113.2828, False),
    ("D357", "Highway 825 / Sturgeon River", 53.7872, -113.2232, False),
    ("Q358", "St. Albert Trail / Sturgeon River", 53.6368, -113.6237, False),
    (
        "Q359",
        "St. Albert Trail / Sir Winston Churchill Avenue",
        53.6321,
        -113.6222,
        False,
    ),
    ("Q360", "Footbridge over Highway 2, St. Albert", 53.6427, -113.6258, False),
    ("Z361", "Ray Gibbon Drive / Sturgeon River", 53.6197, -113.6569, False),
    ("Z362", "Boudreau Road / Sturgeon River", 53.6473, -113.6135, False),
    ("Z363", "Children's Bridge", 53.6320, -113.6319, False),
    ("Z364", "Berrymore footbridge", 53.6416, -113.6197, False),
    ("Z365", "Braeside Ravine footbridge", 53.6418, -113.6089, False),
    ("Z366", "Otter Crescent footbridge", 53.6518, -113.6043, False),
    ("Z367", "CN over Victoria Trail", 53.5760, -113.3829, False),
    ("Z368", "Victoria Trail / Kennedale Ravine", 53.5855, -113.3841, False),
    ("Z369", "137 Avenue over CN and LRT", 53.5979, -113.4185, False),
    ("Z370", "50 Street over CN and LRT", 53.5998, -113.4140, False),
    ("Z371", "CN over Fort Road", 53.5835, -113.4466, False),
    ("Z372", "CN over the LRT", 53.5849, -113.4380, False),
    ("Z373", "CN over 66 Street", 53.5835, -113.4429, False),
    ("Z374", "CN over 82 Street", 53.5836, -113.4672, False),
    ("Z375", "Trail bridge, Kernohan Ravine", 53.5931, -113.3800, False),
    (
        "Z376",
        "Trail bridge, Kennedale Ravine near 34 Street",
        53.5879,
        -113.3929,
        False,
    ),
    ("Z377", "CN over 137 Avenue", 53.5996, -113.5653, False),
    ("Z408", "111 Street / Blackmud Creek", 53.44536, -113.51671, False),
    ("B409", "D.L. MacDonald Yard", 53.5960, -113.4206, False),
    ("B410", "Gerry Wright LRT yard", 53.4869, -113.4394, False),
    ("B411", "Lewis Farms LRT yard", 53.5215, -113.6645, False),
    ("B412", "Llew Lawrence LRT yard", 53.4304, -113.5407, False),
]

# Alberta crossings of the North Saskatchewan from the headwaters to the Saskatchewan border.
# Upstream to downstream. Not plotted on the regional map; gen_poi.py reads them for the POI markers.
ALBERTA_RIVER = [
    ("R284", "Old Icefields Parkway bridge (OSM 779008261)", 52.1725, -117.0638, False),
    ("R285", "Old Icefields Parkway bridge (OSM 779008260)", 52.1720, -117.0580, False),
    ("R286", "Track bridge (OSM 663996306)", 52.1209, -116.9839, False),
    ("R287", "Saskatchewan River Crossing, Highway 93", 51.9700, -116.7210, False),
    ("R288", "Bighorn Dam", 52.3178, -116.3310, False),
    ("R289", "Highway 734, south of Nordegg", 52.3960, -116.0750, False),
    ("R290", "CN, southwest of Rocky Mountain House", 52.3440, -115.0340, False),
    ("R291", "Highway 11, Rocky Mountain House", 52.4100, -114.9540, False),
    ("R292", "CN, Rocky Mountain House", 52.3750, -114.9410, False),
    ("R293", "Highway 11A, Rocky Mountain House", 52.3760, -114.9370, False),
    ("R294", "Highway 22, east of Drayton Valley", 53.2060, -114.9290, False),
    ("R295", "Highway 759, south of Tomahawk", 53.3150, -114.7580, False),
    ("R296", "Highway 770, northeast of Genesee", 53.3770, -114.2790, False),
    ("R323", "Vinca Bridge, Highway 38", 53.8880, -112.9740, False),
    ("R324", "Highway 831, south of Waskatenau", 54.0600, -112.7800, False),
    ("R325", "Highway 855, south of Smoky Lake", 53.9900, -112.4760, False),
    ("R326", "Highway 857, north of Willingdon", 53.9750, -112.1500, False),
    ("R327", "Highway 36, Brosseau to Duvernay", 53.7900, -111.6890, False),
    ("R328", "Highway 881, south of St. Paul", 53.7550, -111.2220, False),
    ("R329", "Highway 41, south of Elk Point", 53.8620, -110.8970, False),
    ("R330", "Highway 893, south of Heinsburg", 53.7710, -110.5330, False),
    ("R331", "Highway 897, north of Marwayne", 53.6600, -110.3360, False),
    (
        "R332",
        "Highway 17, Onion Lake, Alberta-Saskatchewan border",
        53.6030,
        -110.0120,
        False,
    ),
]

# code, name, lat, lon, state. state is open, construction, or proposed.
# Centres match lrt.md. Construction and proposed centres are on the mapped centreline.
LRT_STRUCTURES = [
    ("T127", "Davies viaduct", 53.5003, -113.4486, "open"),
    ("T128", "Whitemud LRT bridge", 53.4852, -113.4422, "open"),
    ("T129", "Capital Line / Whitemud", 53.4828, -113.5165, "open"),
    ("T130", "Capital Line / 118 Ave", 53.5704, -113.4586, "open"),
    ("T131", "87 Avenue guideway", 53.5205, -113.618, "construction"),
    ("T132", "Henday LRT, Lewis Estates", 53.5224, -113.6584, "construction"),
    ("T133", "Stony Plain Road bridge", 53.5478, -113.5458, "construction"),
    ("T134", "Blackmud Creek LRT", 53.44545, -113.51715, "construction"),
    ("T135", "Henday LRT, Heritage Valley", 53.4354, -113.5237, "construction"),
    ("T136", "Walker Bridge", 53.586, -113.515, "proposed"),
]

# code, name, lat, lon, kind. kind is open, elevated, built, construction, or proposed.
# Elevated stations are open or under construction and sit on a viaduct.
# P codes match lrt.md. They are not bridge numbers.
LRT_STATIONS = [
    ("P137", "Clareview", 53.60177, -113.41142, "open"),
    ("P138", "Belvedere", 53.58805, -113.43348, "open"),
    ("P139", "Coliseum", 53.57068, -113.45838, "open"),
    ("P140", "Stadium", 53.55995, -113.47071, "open"),
    ("P150", "Churchill", 53.54377, -113.48904, "open"),
    ("P141", "Health Sciences", 53.52006, -113.52589, "open"),
    ("P142", "McKernan", 53.51308, -113.52619, "open"),
    ("P143", "South Campus", 53.50287, -113.52842, "open"),
    ("P144", "Southgate", 53.48576, -113.51678, "open"),
    ("P145", "Century Park", 53.45731, -113.51637, "open"),
    ("P146", "Kingsway", 53.55803, -113.50147, "open"),
    ("P147", "NAIT", 53.56695, -113.50909, "open"),
    ("P148", "Blatchford Gate", 53.57695, -113.51041, "built"),
    ("P149", "102 Street", 53.54317, -113.49524, "open"),
    ("P151", "Quarters", 53.54440, -113.48405, "open"),
    ("P152", "Muttart", 53.53621, -113.48000, "open"),
    ("P153", "Strathearn", 53.53171, -113.46231, "open"),
    ("P154", "Holyrood", 53.52751, -113.45740, "open"),
    ("P155", "Bonnie Doon", 53.51981, -113.45538, "open"),
    ("P156", "Avonmore", 53.51046, -113.45508, "open"),
    ("P157", "Davies", 53.49988, -113.44415, "elevated"),
    ("P158", "Millbourne", 53.47469, -113.43896, "open"),
    ("P159", "Grey Nuns", 53.46243, -113.43451, "open"),
    ("P160", "Mill Woods", 53.45839, -113.43097, "open"),
    ("P161", "Lewis Farms", 53.5228, -113.6670, "construction"),
    ("P162", "Aldergrove", 53.5212, -113.6483, "construction"),
    ("P163", "WEM", 53.5206, -113.624, "elevated-build"),
    ("P164", "Misericordia", 53.5197, -113.613, "elevated-build"),
    ("P165", "Meadowlark", 53.5218, -113.5949, "construction"),
    ("P166", "Glenwood", 53.5316, -113.5903, "construction"),
    ("P167", "Jasper Place", 53.5398, -113.5903, "construction"),
    ("P168", "149 Street", 53.5413, -113.5805, "construction"),
    ("P169", "Grovenor", 53.5432, -113.5646, "construction"),
    ("P170", "Glenora", 53.5465, -113.5503, "construction"),
    ("P171", "124 Street", 53.5470, -113.5368, "construction"),
    ("P172", "Brewery", 53.5462, -113.5277, "construction"),
    ("P173", "116 Street", 53.5462, -113.5204, "construction"),
    ("P174", "MacEwan Arts", 53.5462, -113.5139, "construction"),
    ("P175", "NorQuest", 53.5453, -113.5049, "construction"),
    ("P176", "Alex Decoteau", 53.5430, -113.5020, "construction"),
    ("P177", "Twin Brooks", 53.44031, -113.51857, "construction"),
    ("P178", "Heritage Valley N", 53.42598, -113.54558, "construction"),
    ("P179", "20 Avenue SW", 53.4198, -113.5448, "proposed"),
    ("P180", "Heritage Valley", 53.4102, -113.5455, "proposed"),
    ("P181", "Desrochers", 53.3953, -113.5414, "proposed"),
    ("P182", "Gorman", 53.6218, -113.3704, "proposed"),
    ("P183", "132 Avenue", 53.596, -113.517, "proposed"),
    ("P184", "137 Avenue", 53.602, -113.517, "proposed"),
    ("P185", "145 Avenue", 53.610, -113.517, "proposed"),
    ("P186", "Castle Downs", 53.6160, -113.5269, "proposed"),
    ("P187", "127 Street", 53.6166, -113.5450, "proposed"),
    ("P188", "137 Street", 53.6145, -113.5660, "proposed"),
    ("P189", "Campbell Road", 53.6153, -113.5949, "proposed"),
]

# Station names worth attempting on the regional map. The rest are dots.
LRT_OVERVIEW_NAMES = {
    "Clareview",
    "Century Park",
    "Mill Woods",
    "NAIT",
    "Davies",
    "Lewis Farms",
    "WEM",
    "Heritage Valley N",
    "Desrochers",
    "Gorman",
    "Campbell Road",
}

YELLOWHEAD_ROW = {"Y70", "Y71", "Y75", "Y76", "Y77", "Y79", "Y81"}

LEFT_OFF = {code for code, *_rest in SKIPPED}
CATALOGUE = {row[0]: row for row in (*RIVER, *FREEWAY, *SKIPPED)}

# Numbers are unique across every prefix. Moving a bridge to another road
# changes the letter and keeps the number. A bridge on two roads keeps the
# number from the first road it was counted on: the river, then the Henday,
# then the other highways. Renumbered 2026-12-23 (docs/edmonton-bridges/
# RENUMBERING.md): Yellowhead is 58-87 from west to east, the North
# Saskatchewan is 284-332 from the headwaters to the border, Whitemud is
# 333-343. Free: 1-26, 88-91 (kept for Yellowhead) and 344 up. Add every new
# bridge to a list above, so that the check below sees it.
_NUMBERS: dict[str, str] = {}
for _code, *_rest in (
    *RIVER,
    *FREEWAY,
    *SKIPPED,
    *ALBERTA_RIVER,
    *LRT_STRUCTURES,
    *LRT_STATIONS,
):
    if _NUMBERS.setdefault(_code[1:], _code) != _code:
        raise ValueError(f"{_code} reuses the number of {_NUMBERS[_code[1:]]}")

KEY_GROUPS = [
    (
        "River",
        [
            "R297",
            "R298",
            "R299",
            "R300",
            "R301",
            "R302",
            "R303",
            "R304",
            "R305",
            "R306",
            "R307",
            "R308",
            "R309",
        ],
    ),
    (
        "River",
        [
            "R310",
            "R311",
            "R312",
            "R313",
            "R314",
            "R315",
            "R316",
            "R317",
            "R318",
            "R319",
            "R320",
            "R321",
            "R322",
        ],
    ),
    (
        "Henday",
        [
            "H27",
            "H28",
            "H29",
            "H30",
            "H31",
            "H32",
            "H33",
            "H34",
            "H35",
            "H36",
            "H37",
            "H38",
            "H39",
            "H40",
            "H41",
            "H348",
            "H42",
        ],
    ),
    (
        "Henday",
        [
            "H43",
            "H44",
            "H45",
            "H350",
            "H46",
            "H47",
            "H48",
            "H49",
            "H50",
            "H51",
            "H52",
            "H53",
            "H54",
            "H55",
            "H56",
            "H57",
            "H281",
            "H282",
            "H283",
        ],
    ),
    (
        "Yellowhead",
        [
            "Y58",
            "Y59",
            "Y60",
            "Y61",
            "Y62",
            "Y63",
            "Y64",
            "Y65",
            "Y66",
            "Y67",
            "Y68",
            "Y69",
            "Y70",
            "Y71",
            "Y72",
        ],
    ),
    (
        "Yellowhead",
        [
            "Y73",
            "Y74",
            "Y75",
            "Y76",
            "Y77",
            "Y78",
            "Y79",
            "Y80",
            "Y81",
            "Y82",
            "Y83",
            "Y84",
            "Y85",
            "Y86",
            "Y87",
        ],
    ),
    (
        "Whitemud",
        [
            "W379",
            "W333",
            "W380",
            "W334",
            "W381",
            "W382",
            "W335",
            "W336",
            "W383",
            "W384",
            "W337",
            "W338",
            "W385",
            "W339",
            "W386",
            "W387",
            "W388",
            "W389",
            "W340",
            "W395",
            "W390",
            "W391",
            "W392",
            "W393",
            "W341",
            "W342",
            "W394",
            "W343",
        ],
    ),
    (
        "Highway 2",
        [
            "Q92",
            "Q93",
            "Q94",
            "Q95",
            "Q96",
            "Q97",
            "Q98",
            "Q99",
            "Q100",
            "Q101",
            "Q396",
            "Q102",
            "Q346",
            "Q349",
            "Q103",
        ],
    ),
    (
        "SPF / 16A",
        [
            "S104",
            "S106",
            "S344",
            "S105",
            "S345",
            "S107",
            "A108",
            "A109",
            "A110",
            "A111",
            "M112",
            "L113",
        ],
    ),
    (
        "Groat / other",
        [
            "D114",
            "D115",
            "G116",
            "G347",
            "G117",
            "G118",
            "G119",
            "C120",
            "C121",
            "C122",
            "C123",
            "Z124",
            "Z125",
            "Z126",
        ],
    ),
]


def route(*items: str | tuple[float, float]) -> list[tuple[float, float]]:
    """Polyline through catalogue centres. A string is a bridge code."""
    lookup = {
        code: (lat, lon) for code, _name, lat, lon, _est in RIVER + FREEWAY + SKIPPED
    }
    points = []
    for item in items:
        point = lookup[item] if isinstance(item, str) else item
        if points and point == points[-1]:
            continue
        points.append(point)
    return points


# Upstream to downstream, one vertex per crossing. R299 shares R298's centre.
RIVER_LINE = route(
    "R297",
    "R298",
    "R300",
    "R301",
    "R302",
    "R303",
    "R304",
    "R305",
    "R306",
    "R307",
    "R308",
    "R309",
    "R310",
    "R311",
    "R312",
    "R313",
    "R314",
    "R315",
    "R316",
    "R317",
    "R318",
    "R319",
    "R320",
    "R321",
    "R322",
)

# Each line is ordered along the road and uses the plotted bridge centres.
FREEWAYS = [
    (
        "Anthony Henday Dr",
        route(
            "H27",
            "H28",
            "H29",
            "H30",
            "H31",
            "R298",
            "H32",
            "H33",
            "H34",
            "H35",
            "H36",
            "H37",
            "H38",
            "H39",
            "H40",
            "H41",
            "H348",
            "H42",
            "H43",
            "H44",
            "H45",
            "H350",
            "H46",
            "H47",
            "H48",
            "R319",
            "H49",
            "H50",
            "H51",
            "H52",
            "H53",
            "H54",
            "H55",
            "H56",
            "H57",
            "H27",
        ),
    ),
    (
        "Yellowhead Tr",
        route(
            (53.570, -114.250),
            "Y58",
            "Y59",
            "Y60",
            "Y61",
            "Y62",
            "Y63",
            "Y64",
            "H39",
            "Y65",
            "Y67",
            "Y68",
            "Y70",
            "Y71",
            "Y75",
            "Y76",
            "Y77",
            "Y79",
            "Y81",
            "R316",
            "R317",
            "Y82",
            "H50",
            "Y83",
            "Y84",
            "Y85",
            "Y86",
            "Y87",
            (53.570, -113.120),
        ),
    ),
    (
        "Whitemud Dr",
        route(
            "H36",
            "W379",
            "W333",
            "W380",
            "W334",
            "W381",
            "W382",
            "W335",
            "W336",
            "W383",
            "W384",
            "R302",
            "W337",
            "W338",
            "W385",
            "W339",
            "W386",
            "W387",
            "W388",
            "W389",
            "W340",
            "W395",
            "W390",
            "W391",
            "W392",
            "W393",
            "W341",
            "W342",
            "W394",
            "W343",
            "H53",
        ),
    ),
    (
        "QE2",
        route(
            "Q92",
            "Q93",
            "Q94",
            "Q95",
            "Q96",
            "Q97",
            "Q98",
            "Q99",
            "Q100",
            "H27",
            "Q101",
            "W340",
        ),
    ),
    ("Sherwood Park Fwy", route("S104", "S106", "S344", "S105", "S345", "S107", "H52")),
    ("Hwy 14", route((53.428, -113.116), "L113", "H54")),
    (
        "Highway 16A",
        route("H38", "A111", "A110", "A109", "A108", (53.548, -114.120), "Y58"),
    ),
    # South stub reaches the Highway 625 junction. North of the Yellowhead it bends east to Highway 15.
    (
        "Highway 21",
        route(
            (53.31043, -113.24487),
            (53.33773, -113.24502),
            "L113",
            "Y86",
            (53.67828, -113.24510),
            (53.69620, -113.21643),
        ),
    ),
    # Devon bridge is west of the town. Highway 19 meets Highway 60 on the straight leg south of that curve.
    (
        "Highway 60",
        route(
            (53.33612, -113.73297),
            (53.36298, -113.73342),
            (53.36791, -113.73988),
            "R297",
            (53.37776, -113.76256),
            "A110",
            "Y63",
        ),
    ),
    ("Highway 19", route((53.33612, -113.73297), "Q97")),
    # East of the QE2 the same road is Highway 625, through Nisku and Beaumont to Highway 21.
    ("Highway 625", route("Q97", (53.33773, -113.24502))),
    # Highway 2 from the north becomes Ray Gibbon Drive, then St. Albert Trail, then Groat Road.
    (
        "Highway 2 / Groat",
        route(
            "G116",
            "R304",
            "G117",
            "G118",
            "G119",
            "Y71",
            "H42",
            "Q102",
            "Q349",
            "Q103",
            (53.822, -113.651),
        ),
    ),
    ("Highway 642", route((53.802, -113.700), "Q103", (53.802, -113.620))),
    ("Township Road 490", route((53.192, -113.640), "Q92", (53.192, -113.550))),
    ("Highway 28A", route((53.71601, -113.32071), "D115")),
    (
        "Highway 28",
        route(
            "H45",
            (53.65193, -113.49173),
            "D114",
            (53.66378, -113.50385),
            (53.71189, -113.50344),
            (53.72220, -113.49604),
            (53.82484, -113.49561),
            (53.83262, -113.48525),
            (53.83337, -113.34033),
            (53.84112, -113.32665),
            "D115",
            (53.85600, -113.32250),
        ),
    ),
    # From Highway 15 west of the river to the Highway 2 interchange. Crosses Highway 28A.
    (
        "Highway 37",
        route(
            (53.71389, -113.25991),
            (53.71590, -113.26288),
            (53.71601, -113.32071),
            "Q346",
            "Q102",
        ),
    ),
    # Leaves the QE2 at the Leduc interchange and runs southeast. The designation continues past the frame.
    (
        "Highway 2A",
        route(
            "Q95",
            (53.25163, -113.55716),
            (53.24240, -113.53884),
            (53.17068, -113.51238),
            (53.13369, -113.49456),
        ),
    ),
    # Capilano Drive becomes Wayne Gretzky Drive, then Manning Drive, then Highway 15.
    (
        "Capilano / Manning",
        route(
            "C120",
            "R312",
            "C121",
            "C122",
            "C123",
            "Y77",
            "H47",
            (53.66993, -113.34279),
            (53.69383, -113.30608),
            (53.71389, -113.25991),
            "R321",
            "M112",
            (53.69620, -113.21643),
            (53.728, -113.120),
        ),
    ),
]

# Road names on the regional map, anchored on the line: lat, lon, prefer.
ROAD_LABELS = [
    ("Anthony Henday Dr", 53.526, -113.668, "w"),
    ("Anthony Henday Dr", 53.648, -113.430, "n"),
    ("Yellowhead Tr", 53.574, -113.760, "n"),
    ("Whitemud Dr", 53.478, -113.460, "s"),
    ("QE2", 53.345, -113.552, "e"),
    ("Manning Dr", 53.668, -113.310, "nw"),
    ("Gretzky Dr", 53.598, -113.424, "s"),
    ("St. Albert Tr", 53.604, -113.582, "w"),
    ("Hwy 14", 53.438, -113.210, "n"),
    ("Highway 16", 53.578, -114.120, "n"),
    ("Highway 16A", 53.534, -113.980, "s"),
    ("Highway 60", 53.470, -113.770, "w"),
    ("Highway 19", 53.343, -113.650, "n"),
    ("Highway 625", 53.332, -113.390, "s"),
    ("Highway 21", 53.500, -113.230, "e"),
    ("Highway 21", 53.640, -113.230, "e"),
    ("Highway 2", 53.690, -113.545, "e"),
    ("Highway 2A", 53.200, -113.525, "e"),
    ("Highway 642", 53.810, -113.690, "n"),
    ("Highway 28A", 53.770, -113.321, "e"),
    ("Highway 28", 53.760, -113.496, "e"),
    ("Highway 28", 53.838, -113.360, "s"),
    ("Highway 37", 53.722, -113.420, "n"),
    ("Groat Road", 53.528, -113.545, "w"),
    ("Capilano Drive", 53.552, -113.430, "e"),
]


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    path = Path(r"C:\Windows\Fonts") / name
    if path.exists():
        return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def box_size(lon0, lon1, lat0, lat1, height: int, pad: int) -> tuple[int, int]:
    cos = math.cos(math.radians((lat0 + lat1) / 2))
    inner_h = height - 2 * pad
    inner_w = inner_h * ((lon1 - lon0) * cos) / (lat1 - lat0)
    return int(round(inner_w + 2 * pad)), height


def make_projector(lon0, lon1, lat0, lat1, width, height, pad):
    cos = math.cos(math.radians((lat0 + lat1) / 2))
    avail_w = width - 2 * pad
    avail_h = height - 2 * pad
    span_x = (lon1 - lon0) * cos
    span_y = lat1 - lat0
    scale = min(avail_w / span_x, avail_h / span_y)
    used_w = span_x * scale
    used_h = span_y * scale
    x0 = pad + (avail_w - used_w) / 2
    y0 = pad + (avail_h - used_h) / 2

    def project(lat: float, lon: float) -> tuple[float, float]:
        x = x0 + (lon - lon0) * cos * scale
        y = y0 + (lat1 - lat) * scale
        return x, y

    return project, scale


def text_size(draw: ImageDraw.ImageDraw, text: str, face) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=face)
    return box[2] - box[0], box[3] - box[1]


class Labels:
    def __init__(self, bounds: tuple[int, int, int, int]):
        self.bounds = bounds
        self.boxes: list[tuple[float, float, float, float]] = []

    def reserve(self, box) -> None:
        self.boxes.append(box)

    def overlaps(self, box, gap: float = 3) -> bool:
        x0, y0, x1, y1 = box
        for a, b, c, d in self.boxes:
            if x0 < c + gap and x1 > a - gap and y0 < d + gap and y1 > b - gap:
                return True
        return False

    def inside(self, box) -> bool:
        x0, y0, x1, y1 = box
        a, b, c, d = self.bounds
        return x0 >= a and y0 >= b and x1 <= c and y1 <= d

    def place(self, draw, text, anchor, face, fill, prefer="e") -> bool:
        tw, th = text_size(draw, text, face)
        ax, ay = anchor
        order = [prefer, "e", "w", "n", "s", "ne", "nw", "se", "sw"]
        seen = []
        for key in order:
            if key not in seen:
                seen.append(key)
        for dist in (11, 18, 28, 40):
            options = {
                "e": (ax + dist, ay - th / 2),
                "w": (ax - dist - tw, ay - th / 2),
                "n": (ax - tw / 2, ay - dist - th),
                "s": (ax - tw / 2, ay + dist),
                "ne": (ax + dist * 0.8, ay - dist - th),
                "nw": (ax - dist * 0.8 - tw, ay - dist - th),
                "se": (ax + dist * 0.8, ay + dist * 0.6),
                "sw": (ax - dist * 0.8 - tw, ay + dist * 0.6),
            }
            for key in seen:
                x, y = options[key]
                box = (x, y, x + tw, y + th)
                if self.inside(box) and not self.overlaps(box):
                    draw.text(
                        (x, y),
                        text,
                        font=face,
                        fill=fill,
                        stroke_width=2,
                        stroke_fill=HALO,
                    )
                    self.boxes.append(box)
                    return True
        return False


def polyline(draw, pts, fill, width):
    if len(pts) >= 2:
        draw.line(pts, fill=fill, width=width, joint="curve")


def dashed(draw, pts, fill, width, on=12, off=8):
    """Draw a dashed polyline. Pattern length is in pixels."""
    if len(pts) < 2:
        return
    drawing = True
    remain = on
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        dist = math.hypot(dx, dy)
        if dist == 0:
            continue
        pos = 0.0
        while pos < dist:
            step = min(remain, dist - pos)
            t0 = pos / dist
            t1 = (pos + step) / dist
            if drawing:
                draw.line(
                    [(x0 + dx * t0, y0 + dy * t0), (x0 + dx * t1, y0 + dy * t1)],
                    fill=fill,
                    width=width,
                )
            pos += step
            remain -= step
            if remain <= 0.5:
                drawing = not drawing
                remain = on if drawing else off


def load_lrt():
    path = Path(__file__).with_name("lrt-tracks.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["routes"]


def lrt_stroke(route):
    """How to draw one chained track. None means leave it off the map."""
    if route.get("service"):
        return None
    pts = route["points"]
    lats = [p[0] for p in pts]
    lons = [p[1] for p in pts]
    # An unnamed proposed way south of Mill Woods. It is not one of the extensions.
    if route["kind"] == "proposed" and max(lons) > -113.43 and min(lats) < 53.50:
        return None
    if route["kind"] == "proposed" and route["length_m"] < 200:
        return None
    # The Blatchford extension is mapped as construction. Phase 1 is built.
    if (
        route["kind"] == "construction"
        and route["length_m"] < 2000
        and max(lons) < -113.50
    ):
        return "open"
    if route["kind"] == "tunnel":
        return "tunnel"
    if route["kind"] == "bridge":
        return "bridge"
    if route["kind"] == "construction":
        return "construction"
    if route["kind"] == "proposed":
        return "proposed"
    return "open"


def on_guideway(lat, lon) -> bool:
    """87 Avenue elevated guideway, 178 Street to 165 Street."""
    return -113.640 <= lon <= -113.605 and lat < 53.525


def draw_lrt_tracks(draw, project, scale_width):
    routes = load_lrt()
    for route in routes:
        stroke = lrt_stroke(route)
        if stroke is None:
            continue
        pts = [project(lat, lon) for lat, lon in route["points"]]
        if stroke == "bridge":
            polyline(draw, pts, LRT_BRIDGE, 5 if scale_width else 4)
        elif stroke == "open":
            polyline(draw, pts, LRT_OPEN, 3 if scale_width else 2)
        elif stroke == "tunnel":
            dashed(draw, pts, LRT_TUNNEL, 2 if scale_width else 1, 5, 5)
        elif stroke == "construction":
            # The guideway reads heavier than the at-grade construction line.
            width = 5 if scale_width else 4
            thin = 2 if scale_width else 2
            run = []
            heavy = None
            for (lat, lon), pt in zip(route["points"], pts):
                flag = on_guideway(lat, lon)
                if heavy is None:
                    heavy = flag
                if flag != heavy and len(run) >= 2:
                    if heavy:
                        polyline(draw, run, LRT_BRIDGE, width)
                    else:
                        dashed(draw, run, LRT_BUILD, thin, 10, 7)
                    run = [run[-1]]
                heavy = flag
                run.append(pt)
            if len(run) >= 2:
                if heavy:
                    polyline(draw, run, LRT_BRIDGE, width)
                else:
                    dashed(draw, run, LRT_BUILD, thin, 10, 7)
        elif stroke == "proposed":
            dashed(draw, pts, LRT_FUTURE, 2 if scale_width else 1, 8, 6)


def lrt_fill(state):
    if state in {"open", "elevated", "built"}:
        return LRT_OPEN
    if state in {"construction", "elevated-build"}:
        return LRT_BUILD
    return LRT_FUTURE


def draw_diamond(draw, x, y, fill, r=5):
    draw.polygon(
        [(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=fill, outline=HALO
    )


def draw_lrt_markers(draw, project, labels, label_names, code_face):
    for code, _name, lat, lon, state in LRT_STRUCTURES:
        x, y = project(lat, lon)
        r = 5
        draw.rectangle([x - r, y - r, x + r, y + r], fill=lrt_fill(state), outline=HALO)
        labels.reserve(marker_box(x, y, r + 2))
    for _code, name, lat, lon, kind in LRT_STATIONS:
        x, y = project(lat, lon)
        fill = lrt_fill(kind)
        if kind in {"elevated", "elevated-build"}:
            draw_diamond(draw, x, y, fill, 6)
            labels.reserve(marker_box(x, y, 8))
        else:
            draw_dot(draw, x, y, fill, 3)
            labels.reserve(marker_box(x, y, 5))
    prefer = {
        "T127": "e",
        "T128": "e",
        "T129": "w",
        "T130": "w",
        "T131": "s",
        "T132": "n",
        "T133": "s",
        "T134": "w",
        "T135": "s",
        "T136": "w",
    }
    for code, _name, lat, lon, state in LRT_STRUCTURES:
        if not label_names and in_inset(lat, lon):
            continue
        if label_names and not in_inset(lat, lon):
            continue
        x, y = project(lat, lon)
        labels.place(
            draw, code, (x, y), code_face, lrt_fill(state), prefer.get(code, "n")
        )
    for _code, name, lat, lon, kind in LRT_STATIONS:
        if label_names:
            if not in_inset(lat, lon):
                continue
        elif name not in LRT_OVERVIEW_NAMES or in_inset(lat, lon):
            continue
        x, y = project(lat, lon)
        labels.place(
            draw, _code if label_names else name, (x, y), code_face, lrt_fill(kind), "s"
        )


def in_inset(lat, lon) -> bool:
    return IN_LAT0 <= lat <= IN_LAT1 and IN_LON0 <= lon <= IN_LON1


def draw_scale(draw, origin, scale_px_per_deg_lat, face):
    """10 km bar. scale is pixels per degree of latitude."""
    px = 10 / 111.32 * scale_px_per_deg_lat
    x, y = origin
    draw.line([(x, y), (x + px, y)], fill=INK, width=3)
    draw.line([(x, y - 4), (x, y + 4)], fill=INK, width=2)
    draw.line([(x + px, y - 4), (x + px, y + 4)], fill=INK, width=2)
    draw.text((x, y + 6), "10 km", font=face, fill=INK)


def draw_north(draw, origin, face):
    x, y = origin
    draw.polygon([(x, y), (x - 6, y + 16), (x + 6, y + 16)], fill=INK)
    draw.text((x - 5, y + 18), "N", font=face, fill=INK)


def marker_box(x, y, r=8):
    return (x - r, y - r, x + r, y + r)


def draw_airport(draw, x, y):
    draw.rectangle([x - 5, y - 5, x + 5, y + 5], fill=AIRPORT)


def draw_dot(draw, x, y, fill, r=4):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=HALO)


def draw_cross(draw, x, y):
    draw.line([(x - 5, y - 5), (x + 5, y + 5)], fill=SKIP, width=2)
    draw.line([(x - 5, y + 5), (x + 5, y - 5)], fill=SKIP, width=2)


def joined_codes(codes: list[str]) -> str:
    ordered = sorted(codes, key=lambda code: (code[0], int(code[1:])))
    prefix = ordered[0][0]
    numbers = [int(code[1:]) for code in ordered]
    if len(ordered) >= 2 and all(code[0] == prefix for code in ordered):
        if numbers == list(range(numbers[0], numbers[-1] + 1)):
            return f"{ordered[0]}–{ordered[-1]}"
    return " ".join(ordered)


def label_for(codes: list[str]) -> str:
    ordered = sorted(codes, key=lambda code: (code[0], int(code[1:])))
    if len(ordered) == 1 and ordered[0] in CROSS:
        return f"{ordered[0]} {CROSS[ordered[0]]}"
    return joined_codes(ordered)


def stack_above(draw, labels: Labels, items, face, fill) -> None:
    """Put short labels above marks, stepping up a row when neighbours collide."""
    for x, y, text in sorted(items, key=lambda item: item[0]):
        tw, th = text_size(draw, text, face)
        placed = False
        for tier in range(8):
            ly = y - 16 - th - tier * (th + 5)
            lx = x - tw / 2
            box = (lx, ly, lx + tw, ly + th)
            if not labels.inside(box) or labels.overlaps(box, gap=2):
                continue
            draw.line([(x, y - 8), (x, ly + th)], fill=fill, width=1)
            draw.text(
                (lx, ly), text, font=face, fill=fill, stroke_width=2, stroke_fill=HALO
            )
            labels.reserve(box)
            placed = True
            break
        if not placed:
            labels.place(draw, text, (x, y), face, fill, "n")


def group_nearby(items, min_px=14):
    """Greedy groups of (x, y, code) that sit on top of each other."""
    groups = []
    used = set()
    for i, item in enumerate(items):
        if i in used:
            continue
        group = [item]
        used.add(i)
        changed = True
        while changed:
            changed = False
            for j, other in enumerate(items):
                if j in used:
                    continue
                if any(
                    math.hypot(other[0] - g[0], other[1] - g[1]) < min_px for g in group
                ):
                    group.append(other)
                    used.add(j)
                    changed = True
        groups.append(group)
    return groups


def draw_panel(width, height, lon0, lon1, lat0, lat1, label_names: bool):
    pad = 36 if label_names else 32
    image = Image.new("RGB", (width, height), PANEL)
    draw = ImageDraw.Draw(image)
    project, scale = make_projector(lon0, lon1, lat0, lat1, width, height, pad)
    labels = Labels((6, 6, width - 6, height - 6))
    name_face = font(15 if label_names else 13, bold=True)
    code_face = font(12, bold=True)
    road_face = font(15 if label_names else 14)

    for _name, pts in FREEWAYS:
        polyline(
            draw, [project(lat, lon) for lat, lon in pts], LINE, 3 if label_names else 2
        )
    polyline(
        draw,
        [project(lat, lon) for lat, lon in RIVER_LINE],
        RIVER_COLOR,
        5 if label_names else 4,
    )
    draw_lrt_tracks(draw, project, label_names)

    if not label_names:
        ring = [
            project(lat, lon)
            for lat, lon in (
                (IN_LAT0, IN_LON0),
                (IN_LAT0, IN_LON1),
                (IN_LAT1, IN_LON1),
                (IN_LAT1, IN_LON0),
                (IN_LAT0, IN_LON0),
            )
        ]
        draw.line(ring, fill=INSET_FRAME, width=2)
    else:
        # Keep the panel title clear of the crosses along the top.
        labels.reserve((0, 0, 230, 28))

    for code, _name, lat, lon, _est in FREEWAY:
        x, y = project(lat, lon)
        draw_dot(draw, x, y, FREEWAY_DOT, 4)
        labels.reserve(marker_box(x, y))
    for code, _name, lat, lon, _est in RIVER:
        x, y = project(lat, lon)
        draw_dot(draw, x, y, RIVER_DOT, 5)
        labels.reserve(marker_box(x, y))
    for code, _name, lat, lon, _est in SKIPPED:
        x, y = project(lat, lon)
        draw_cross(draw, x, y)
        labels.reserve(marker_box(x, y, 9))

    for code, name, lat, lon, prefer in AIRPORTS:
        x, y = project(lat, lon)
        draw_airport(draw, x, y)
        labels.reserve(marker_box(x, y, 8))
        text = code if not label_names else f"{code}  {name}"
        labels.place(draw, text, (x, y), name_face, INK, prefer)

    if not label_names:
        for text, lat, lon, prefer in ROAD_LABELS:
            x, y = project(lat, lon)
            labels.place(draw, text, (x, y), road_face, MUTED, prefer)
        for series in (RIVER, FREEWAY, SKIPPED):
            coded = []
            for code, _name, lat, lon, _est in series:
                if in_inset(lat, lon):
                    continue
                x, y = project(lat, lon)
                coded.append((x, y, code))
            for group in group_nearby(coded, 16):
                x = sum(p[0] for p in group) / len(group)
                y = sum(p[1] for p in group) / len(group)
                codes = [p[2] for p in group]
                text = label_for(codes)
                fill = SKIP if all(code in LEFT_OFF for code in codes) else INK
                labels.place(draw, text, (x, y), code_face, fill, "e")
    else:
        skips = []
        others = []
        for code, _name, lat, lon, _est in SKIPPED:
            if not in_inset(lat, lon):
                continue
            x, y = project(lat, lon)
            if code in YELLOWHEAD_ROW:
                skips.append((x, y, code))
            else:
                others.append((x, y, code, "s"))
        stack_above(draw, labels, skips, code_face, SKIP)
        for code, _name, lat, lon, _est in RIVER + FREEWAY:
            if not in_inset(lat, lon):
                continue
            x, y = project(lat, lon)
            prefer = (
                "s"
                if code.startswith("R") or code in LEFT_OFF
                else "w" if lon < -113.55 else "e"
            )
            others.append((x, y, code, prefer))
        for group in group_nearby([(x, y, code) for x, y, code, _prefer in others], 18):
            x = sum(p[0] for p in group) / len(group)
            y = sum(p[1] for p in group) / len(group)
            codes = [p[2] for p in group]
            text = label_for(codes)
            left = all(code in LEFT_OFF for code in codes)
            prefer = (
                "s"
                if text.startswith("R") or left
                else "e" if x > width * 0.62 else "w"
            )
            fill = SKIP if left else INK
            labels.place(draw, text, (x, y), code_face, fill, prefer)

    draw_lrt_markers(draw, project, labels, label_names, code_face)
    return image, draw, project, scale


def swatch_row(draw, x, y, face):
    draw.rectangle([x, y, x + 10, y + 10], fill=AIRPORT)
    draw.text((x + 16, y - 3), "Airport", font=face, fill=INK)
    draw.ellipse([x + 92, y, x + 102, y + 10], fill=RIVER_DOT)
    draw.text((x + 108, y - 3), "River list", font=face, fill=INK)
    draw.ellipse([x + 196, y, x + 206, y + 10], fill=FREEWAY_DOT)
    draw.text((x + 212, y - 3), "Freeway list", font=face, fill=INK)
    draw.line([(x + 320, y), (x + 330, y + 10)], fill=SKIP, width=2)
    draw.line([(x + 320, y + 10), (x + 330, y)], fill=SKIP, width=2)
    draw.text((x + 336, y - 3), "Named, then left off", font=face, fill=INK)
    draw.line([(x + 500, y + 5), (x + 528, y + 5)], fill=RIVER_COLOR, width=3)
    draw.text((x + 534, y - 3), "River", font=face, fill=INK)
    draw.line([(x + 590, y + 5), (x + 618, y + 5)], fill=LINE, width=3)
    draw.text((x + 624, y - 3), "Freeway", font=face, fill=INK)
    draw.line([(x + 710, y + 5), (x + 738, y + 5)], fill=LRT_OPEN, width=3)
    draw.text((x + 744, y - 3), "LRT, open", font=face, fill=INK)
    draw.line([(x + 840, y + 5), (x + 868, y + 5)], fill=LRT_BUILD, width=3)
    draw.text((x + 874, y - 3), "LRT, building", font=face, fill=INK)
    draw.line([(x + 990, y + 5), (x + 1018, y + 5)], fill=LRT_FUTURE, width=3)
    draw.text((x + 1024, y - 3), "LRT, not funded", font=face, fill=INK)


# The column heading already names the road, so a long entry can drop that
# prefix. Later replacements only apply if the line still crosses the column.
KEY_PREFIXES = (
    ("North Henday / ", ""),
    ("Henday / ", ""),
    ("Henday at ", ""),
    ("Yellowhead / ", ""),
    ("Yellowhead at ", ""),
    ("Highway 16 / ", ""),
    ("Whitemud / ", ""),
    ("Highway 2 / ", ""),
    ("QE2 / ", ""),
    ("Sherwood Park Fwy", "SPF"),
    ("Highway 16A / ", "16A / "),
    ("SPF / ", ""),
    (" / Henday", ""),
)
KEY_WORDS = (
    ("Fort Saskatchewan", "Fort Sask"),
    ("Highway ", "Hwy "),
    ("Avenue", "Ave"),
    ("Street", "St"),
    ("Road", "Rd"),
    ("Drive", "Dr"),
    (" Footbridge", ""),
)
KEY_SPECIAL = {
    "R314": "Ainsworth Dyer",
    "C123": "Moellmann Bridge",
    "G116": "Hawrelak access",
}


def key_mark(draw, face, code, name, estimated, limit):
    """Entry text that stays inside the key column."""

    def width(text):
        box = draw.textbbox((0, 0), text, font=face)
        return box[2] - box[0]

    def mark(text):
        return f"{code}  {text}" + ("  *" if estimated else "")

    if width(mark(name)) <= limit:
        return mark(name)
    text = KEY_SPECIAL.get(code, name)
    if code not in KEY_SPECIAL:
        for old, new in KEY_PREFIXES:
            if text.startswith(old) or (old in text and not old.endswith(" ")):
                text = text.replace(old, new, 1)
                if width(mark(text)) <= limit:
                    return mark(text)
        for old, new in KEY_WORDS:
            if old not in text:
                continue
            text = text.replace(old, new)
            if width(mark(text)) <= limit:
                return mark(text)
    return mark(text)


def draw_key(draw, x, y, width, face, head):
    columns = [
        (title, [CATALOGUE[code] for code in codes], False)
        for title, codes in KEY_GROUPS
    ]
    columns.append(("Airports", None, True))
    gap = 12
    col_w = (width - gap * (len(columns) - 1)) / len(columns)
    limit = col_w - 16
    bottom = y
    for i, (title, rows, airports) in enumerate(columns):
        cx = x + i * (col_w + gap)
        yy = y
        draw.text((cx, yy), title, font=head, fill=INK)
        yy += 22
        if airports:
            for code, name, _lat, _lon, _prefer in AIRPORTS:
                draw.rectangle([cx, yy + 2, cx + 8, yy + 10], fill=AIRPORT)
                draw.text((cx + 14, yy - 2), f"{code}  {name}", font=face, fill=INK)
                yy += 17
            bottom = max(bottom, yy)
            continue
        for code, name, _lat, _lon, est in rows:
            mark = key_mark(draw, face, code, name, est, limit)
            fill = SKIP if code in LEFT_OFF else INK
            draw.text((cx, yy), mark, font=face, fill=fill)
            yy += 16
        bottom = max(bottom, yy)
    return bottom


def draw_lrt_key(draw, x, y, width, face, head):
    draw.text((x, y), "Light rail", font=head, fill=INK)
    yy = y + 24
    per = 5
    col_w = width / 2
    for i in range(2):
        cx = x + i * col_w
        cy = yy
        for code, name, _lat, _lon, state in LRT_STRUCTURES[i * per : (i + 1) * per]:
            fill = lrt_fill(state)
            draw.rectangle([cx, cy + 2, cx + 8, cy + 10], fill=fill)
            draw.text((cx + 14, cy - 2), f"{code}  {name}", font=face, fill=fill)
            cy += 16
    draw.text(
        (x, yy + per * 16 + 6),
        "Green is open. Orange is under construction. Slate is design only. Diamonds are elevated stations. Small dots are the other above-ground stations.",
        font=face,
        fill=MUTED,
    )


def main():
    margin = 28
    title_h = 86
    ov_h = 1080
    ov_w, _ = box_size(LON0, LON1, LAT0, LAT1, ov_h, 32)
    in_h = 640
    in_w, _ = box_size(IN_LON0, IN_LON1, IN_LAT0, IN_LAT1, in_h, 36)
    gap = 22
    key_h = 490
    lrt_h = 150
    foot_h = 180
    width = margin + ov_w + gap + in_w + margin
    height = margin + title_h + ov_h + 36 + key_h + lrt_h + foot_h + margin

    image = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(image)
    title = font(26, bold=True)
    sub = font(15)
    head = font(16, bold=True)
    body = font(14)
    small = font(13)

    draw.text(
        (margin, margin),
        "Edmonton airports, freeways, bridges, and light rail",
        font=title,
        fill=INK,
    )
    draw.text(
        (margin, margin + 36),
        "Simplified sketch of the three scenery lists. North is up. Lines run through the listed centres, not surveyed centrelines.",
        font=sub,
        fill=MUTED,
    )

    overview, _od, _op, oscale = draw_panel(
        ov_w, ov_h, LON0, LON1, LAT0, LAT1, label_names=False
    )
    inset, _id, _ip, _is = draw_panel(
        in_w, in_h, IN_LON0, IN_LON1, IN_LAT0, IN_LAT1, label_names=True
    )

    ox = margin
    oy = margin + title_h
    image.paste(overview, (ox, oy))
    draw.rectangle([ox, oy, ox + ov_w, oy + ov_h], outline=FRAME)
    draw_north(draw, (ox + 18, oy + 16), font(14, bold=True))
    draw_scale(draw, (ox + 18, oy + ov_h - 36), oscale, small)

    ix = margin + ov_w + gap
    iy = oy
    image.paste(inset, (ix, iy))
    draw.rectangle([ix, iy, ix + in_w, iy + in_h], outline=INSET_FRAME, width=2)
    draw.text((ix + 12, iy + 8), "Downtown to Davies", font=head, fill=INK)

    swatch_row(draw, margin, oy + ov_h + 14, body)
    draw_key(draw, margin, oy + ov_h + 40, width - 2 * margin, body, head)
    draw_lrt_key(draw, margin, oy + ov_h + 40 + key_h, width - 2 * margin, body, head)

    foot = (
        "Squares are the six fields. Blue dots are the river list. Brown dots are the freeway list. "
        "Red crosses were named and then left off: Yellowhead interchanges, including the City Centre helicopter route, "
        "the Mill Creek trestle, Henday diamonds that are not brown dots, Whitemud and Terwillegar overpasses, "
        "and the Groat Road and Capilano Drive bridges north of the river. "
        "Rabbit Hill Road on the Henday is still not plotted. "
        "Highway 16 west of the Henday, Highway 21, and the other new crosses are on this map and still left off the include list. "
        "Green lines are open LRT. A thick green line is an open viaduct or LRT bridge, including Davies (T127). "
        "Orange dashes are track under construction. The thick stretch on 87 Avenue is the West Edmonton Mall guideway (T131). "
        "Slate dashes are mapped alignments that are not funded: Gorman, Capital Line South to Desrochers, and the Metro Line to Campbell Road. "
        "Grey dashes are tunnels. Green, orange, and slate squares are the LRT structures. Diamonds are elevated stations. "
        "Nothing is drawn from Desrochers to the airport, or west of Campbell Road into St. Albert. T133 is the new Stony Plain Road bridge at the G118 crossing."
    )
    # Wrap the footnote into the full width.
    words = foot.split()
    line = ""
    fy = oy + ov_h + 40 + key_h + lrt_h + 8
    max_w = width - 2 * margin
    for word in words:
        trial = word if not line else line + " " + word
        if text_size(draw, trial, small)[0] <= max_w:
            line = trial
        else:
            draw.text((margin, fy), line, font=small, fill=MUTED)
            fy += 18
            line = word
    if line:
        draw.text((margin, fy), line, font=small, fill=MUTED)

    image.save(OUT, "PNG")
    print(f"wrote {OUT} ({image.size[0]}x{image.size[1]})")


if __name__ == "__main__":
    main()
