
DEVICE_DATABASE = {
    "Samsung": {
        "Galaxy A15": {
            "screen_hz": 90,
            "display": "AMOLED",
            "touch_profile": "standard"
        },
        "Galaxy A55": {
            "screen_hz": 120,
            "display": "AMOLED",
            "touch_profile": "standard"
        }
    },

    "Xiaomi": {
        "Redmi Note 13": {
            "screen_hz": 120,
            "display": "AMOLED",
            "touch_profile": "standard"
        },
        "POCO X6 Pro": {
            "screen_hz": 120,
            "display": "AMOLED",
            "touch_profile": "performance"
        }
    },

    "Apple": {
        "iPhone 13": {
            "screen_hz": 60,
            "display": "OLED",
            "touch_profile": "standard"
        },
        "iPhone 14": {
            "screen_hz": 60,
            "display": "OLED",
            "touch_profile": "standard"
        }
    },

    "Honor": {
        "X9b": {
            "screen_hz": 120,
            "display": "AMOLED",
            "touch_profile": "standard"
        }
    }
}


def get_device(brand: str, model: str):
    brand = brand.strip()
    model = model.strip()

    if brand not in DEVICE_DATABASE:
        return None

    return DEVICE_DATABASE[brand].get(model)


def get_brands():
    return list(DEVICE_DATABASE.keys())


def get_models(brand: str):
    if brand not in DEVICE_DATABASE:
        return []

    return list(DEVICE_DATABASE[brand].keys())
