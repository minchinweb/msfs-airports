"""Z441 CPKC bridge at Gwynne, east: the CPKC Wetaskiwin Subdivision over Pipestone Creek.

Sourced and assumed as in site_z440.py: line and length from OSM (docs/edmonton-bridges/reference/Z441-cpkc-gwynne-east), grey ballasted deck
about 6 m wide from a satellite view; three spans, girders and piers assumed; stands on the sim's ground (no LiDAR).
"""

from site_z440 import cpkc


def build():
    return cpkc(
        "Z441",
        "CPKC bridge at Gwynne, east",
        "br_z441_cpkc_gwynne_east",
        "Z441-cpkc-gwynne-east",
        420708283,
        (8.0, 14.9, 8.0),
        -8.0,
        shift=6.2,
    )
