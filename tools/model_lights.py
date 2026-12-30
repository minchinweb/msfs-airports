"""Add a flashing light to a model that is already saved: call it after the last write of its glTF files."""

import json


def add_flash(
    folder,
    name,
    at,
    color=(1.0, 0.97, 0.9),
    intensity=100000.0,
    per_minute=24.0,
    seconds=0.3,
    phase=0.0,
):
    """An all-round, night-only light flare at `at` (x, y, z in metres), or at each of a list of places, in the full model and its LODs.
    per_minute 0: steady.  phase: seconds after the model appears."""
    places = [at] if isinstance(at[0], (int, float)) else at
    for f in folder.glob(f"{name}*.gltf"):
        g = json.loads(f.read_text())
        for place in places:
            g["nodes"].append(
                {
                    "name": f"{name}_flash",
                    "translation": list(place),
                    "rotation": [0.70710678, 0.0, 0.0, 0.70710678],
                    "extensions": {
                        "ASOBO_street_light": {
                            "color": list(color),
                            "intensity": intensity,
                            "cone_angle": 360.0,
                            "has_symmetry": False,
                            "flash_frequency": per_minute,
                            "flash_duration": seconds,
                            "flash_phase": phase,
                            "rotation_phase": 0.0,
                            "rotation_speed": 0.0,
                            "random_phase": False,
                            "day_night_cycle": True,
                            "flare_enabled": True,
                            "flare_only": True,
                        }
                    },
                }
            )
            g["nodes"][0].setdefault("children", []).append(len(g["nodes"]) - 1)
        used = g.setdefault("extensionsUsed", [])
        if "ASOBO_street_light" not in used:
            used.append("ASOBO_street_light")
        f.write_text(json.dumps(g, indent=1))
