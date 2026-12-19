from pathlib import Path
import tomllib


def load_category(path):
    with path.open("rb") as myfile:
        data = tomllib.load(myfile)
        return data

def build_rules(data):
    mapping = {}
    for cat in data["categories"]:
        for item in data["categories"][cat]:
            if f".{item.lower()}" in mapping and mapping[f".{item.lower()}"] != cat:
                raise ValueError(f".{item.lower()} detected in multiple categories!")
            mapping[f".{item.lower()}"] = cat
    return mapping


def get_category(path, config):
    return config.get(path.suffix.lower(), "Other")
