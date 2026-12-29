"""R285 Old Icefields Parkway bridge, 1939, where the river leaves the cleft (OSM way 779008260).  See oldparkway.py."""

from oldparkway import bridge


def build():
    return bridge(
        "R285",
        "Old Icefields Parkway bridge, 1939",
        "br_r285_old_parkway_1939",
        (52.1720417, -117.0580629),
        (52.1722128, -117.0579878),
        1603.5,
        broken=True,
    )
