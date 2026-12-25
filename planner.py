from pathlib import Path
from rules import get_category
from mover import safe_destination
from journal import get_last_run

def planner_destination(item, folder, config):
    cat = get_category(item, config)
    destination = folder / cat / item.name
    return destination

def build_undo_plan(records):
    runs = get_last_run(records)[::-1]
    lst = []
    for record in runs:
        lst.append((Path(record["dst"]), Path(record["src"])))
    return lst

def collect_files(folder):
    lst = []
    if not folder.is_dir():
        raise ValueError("Not a folder!")
    for i in folder.iterdir():
        if i.is_file() and i.stem[0] != ".":
            lst.append(i)
    return lst

def build_plan(folder, config):
    lst = []
    reserved = set()
    for i in collect_files(folder):
      
        dest = safe_destination(planner_destination(i, folder, config), reserved)
        lst.append((i, dest))
        reserved.add(dest)
        
    return lst