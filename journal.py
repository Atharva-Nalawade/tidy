from pathlib import Path
import json

def read_records(path):
    if not path.exists(): return []
    lst = []
    with path.open("r") as myfile:
        items = myfile.readlines()
        for item in items:
            lst.append(json.loads(item.strip()))
    return lst
def record_data(path, data):
    with path.open("a") as myfile:
        myfile.write(json.dumps(data)+ "\n")
        