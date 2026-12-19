from pathlib import Path
import planner
import mover
import cli
import rules

def main():
    args = cli.parse_input()
    
   
    if args.command == "sort":
        folder = args.folder
        if not folder.is_dir():
                raise ValueError("The folder provide doesn't exist")
        data = rules.load_category(args.rules)
        config = rules.build_rules(data)
        for item in folder.iterdir():
            if item.is_file():
                destination = planner.planner_destination(item, folder, config)
                if not args.dry_run:
                    final = mover.move(item, destination)
                    print(f"{item.name} -> {final}")
                else:
                    print(f"{item.name} -> {destination}")
    elif args.command == "undo":
        print("Undo not implementd yet")
    elif args.command == "dupes":
        print("Dupes not implemented yet")
if __name__ == "__main__":
    main()