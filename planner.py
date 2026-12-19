from pathlib import Path
from rules import get_category

def planner_destination(item, folder, config):
    cat = get_category(item, config)
    destination = folder / cat / item.name
    return destination