from pathlib import Path
import planner
import mover
import cli
import rules
import journal

def main():
    args = cli.parse_input()
    
   
    if args.command == "sort":
        folder = args.folder
        journal_path = folder / ".tidy_journal.jsonl"
        if not folder.is_dir():
                raise ValueError("The folder provide doesn't exist")
        data = rules.load_category(args.rules)
        config = rules.build_rules(data)
        plans = planner.build_plan(args.folder, config)
        for plan in plans:
            if args.dry_run:
                print(f"{plan[0]} -> {plan[1]}")
            else:
                final = mover.move(plan[0], plan[1])
                journal.record_data((journal_path.absolute()), {"src": str(plan[0].absolute()), "dst": str(final.absolute())})
                print(f"{plan[0]} -> {final}")
    elif args.command == "undo":
        print("Undo not implementd yet")
    elif args.command == "dupes":
        print("Dupes not implemented yet")
if __name__ == "__main__":
    main()