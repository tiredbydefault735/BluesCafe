import json
import os

SETTINGS_PATH = "settings.json"


def load_settings():
    if os.path.exists(SETTINGS_PATH):
        with open(SETTINGS_PATH, "r") as f:
            return json.load(f)
    return {"show_complete": False, "show_cancelled": False}


def save_settings(settings):
    with open(SETTINGS_PATH, "w") as f:
        json.dump(settings, f)
