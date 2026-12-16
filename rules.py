from pathlib import Path
import tomllib


def load_category(path):
    with path.open("rb") as myfile:
        data = tomllib.load(myfile)
        return data

def build_rules(data):
    dict = {}
    for cat in data["categories"]:
        for item in data["categories"][cat]:
            if f".{item.lower()}" in dict and dict[f".{item.lower()}"] != cat:
                raise ValueError(f".{item.lower()} detected in multiple categories!")
            dict[f".{item.lower()}"] = cat
    return dict

RULES = build_rules(load_category(Path("rules.toml")))


def get_category(path):
    return RULES.get(path.suffix.lower(), "Other")
