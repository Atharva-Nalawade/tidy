from pathlib import Path
from rules import get_category

def planner_destination(item, folder):
    cat = get_category(item)
    destination = folder / cat / item.name
    return destination