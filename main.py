from pathlib import Path
import planner
import mover
import cli
import rules
import journal
import dupes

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
        records = journal.read_records(journal_path)
        run = journal.latest_run(records) + 1
        for plan in plans:
            if args.dry_run:
                print(f"{plan[0]} -> {plan[1]}")
            else:
                final = mover.move(plan[0], plan[1])
                journal.record_data((journal_path.absolute()), {"src": str(plan[0].absolute()), "dst": str(final.absolute()), "run": run})
                print(f"{plan[0]} -> {final}")

    elif args.command == "undo":
        folder = args.folder
        journal_path = folder / ".tidy_journal.jsonl"
        records = journal.read_records(journal_path)
        plans = planner.build_undo_plan(records)
        restore = []
        for plan in plans:
            move = mover.restore(plan[0], plan[1])
            if not move:
                print(f"{plan[0]} could not be moved")
            else:
                print(f"{plan[0]} -> {plan[1]}")
                restore.append((plan[0], plan[1]))
        print("Restored:", restore)
        journal.rewrite_files(journal_path, records, restore)
    elif args.command == "dupes":
        folder = args.folder
        da_dupes = dupes.find_duplicates(folder)
        c = 0
        if len(da_dupes) == 0:
            print("No duplicates found!")
        for dupe in da_dupes:
            print(f"Duplicate group {c+1}:")
            for item in dupe:
                print(f"  {item}")
            c+=1
        print(f"Number of duplicate groups: {c}")
if __name__ == "__main__":
    main()