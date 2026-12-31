"""R284 Old Icefields Parkway bridge, 1938, where the river drops into the cleft (OSM way 779008261).  See oldparkway.py."""

from oldparkway import bridge


def build():
    return bridge(
        "R284",
        "Old Icefields Parkway bridge, 1938",
        "br_r284_old_parkway_1938",
        (52.1725137, -117.0639342),
        (52.1724636, -117.06367),
        1674.8,
    )
