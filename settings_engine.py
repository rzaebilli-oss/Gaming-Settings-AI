
from typing import Dict, Any


GAME_PROFILES = {
    "PUBG Mobile": {
        "near": {
            "camera": 120,
            "ads": 110,
            "scope": 100,
            "d_pin": 90
        },
        "medium": {
            "camera": 100,
            "ads": 90,
            "scope": 85,
            "d_pin": 75
        },
        "far": {
            "camera": 75,
            "ads": 65,
            "scope": 55,
            "d_pin": 45
        },
        "dpi": 450
    },

    "Free Fire": {
        "near": {
            "general": 190,
            "red_dot": 185,
            "scope_2x": 175,
            "d_pin": 90
        },
        "medium": {
            "general": 175,
            "red_dot": 165,
            "scope_2x": 150,
            "d_pin": 75
        },
        "far": {
            "general": 145,
            "red_dot": 130,
            "scope_2x": 110,
            "d_pin": 55
        },
        "dpi": 450
    }
}


def generate_settings(
    game: str,
    phone_model: str
) -> Dict[str, Any]:

    if game not in GAME_PROFILES:
        raise ValueError("Unsupported game")

    if not phone_model or not phone_model.strip():
        raise ValueError("Phone model is required")

    profile = GAME_PROFILES[game]

    return {
        "game": game,
        "phone_model": phone_model.strip(),

        "sensitivity": {
            "near": profile["near"],
            "medium": profile["medium"],
            "far": profile["far"]
        },

        "dpi": profile["dpi"],

        "status": "initial_preset",
        "note": (
            "Starting preset only. "
            "Not yet calibrated for this phone model."
        )
    }
