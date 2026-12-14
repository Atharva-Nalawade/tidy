from pathlib import Path
import planner
import mover



def main():
    sandbox = Path("sandbox")

    for item in sandbox.iterdir():
        if item.is_file():
            destination = planner.planner_destination(item, sandbox)
            final = mover.move(item, destination)
            #print(f"{item.name} -> {final}")

if __name__ == "__main__":
    main()