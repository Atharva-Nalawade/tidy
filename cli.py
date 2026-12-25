import argparse
from pathlib import Path
def parse_input():
    main = argparse.ArgumentParser()
    sub = main.add_subparsers(dest="command",required=True)
    sort = sub.add_parser("sort")
    undo = sub.add_parser("undo")
    dupes = sub.add_parser("dupes")
    sort.add_argument("folder", help="The directory of the folder you want to sort",type=Path)
    sort.add_argument("--dry-run", action="store_true")
    sort.add_argument("--rules", help="this is the rules of categorization",default="rules.toml", type=Path)
    dupes.add_argument("folder", help="folder to check for duplicates", type=Path)
    undo.add_argument("folder", help="The directory of the folder you want to sort",type=Path)
    parse = main.parse_args()
    return parse