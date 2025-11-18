import json
import os

SAVE_PATH = "save.json"

def load_save():
    if not os.path.exists(SAVE_PATH):
        return {"inventory": {}, "flags": {}}
    with open(SAVE_PATH, "r", encoding="utf8") as f:
        return json.load(f)

def save_data(data):
    with open(SAVE_PATH, "w", encoding="utf8") as f:
        json.dump(data, f, indent=4)

def has_item(item_name):
    data = load_save()
    return data.get("inventory", {}).get(item_name, False)

def set_inventory_item(item_name, value=True):
    data = load_save()
    if "inventory" not in data:
        data["inventory"] = {}
    data["inventory"][item_name] = value
    save_data(data)

def set_flag(flag_name, value=True):
    data = load_save()
    if "flags" not in data:
        data["flags"] = {}
    data["flags"][flag_name] = value
    save_data(data)
