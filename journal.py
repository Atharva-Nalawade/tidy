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

def latest_run(records):
    if len(records) == 0:
        return 0

    num = -1
    for record in records:
        if record["run"] > num:
            num = record["run"]
    return num


def get_last_run(records):
    lst = []
    c = latest_run(records)

    for record in records:
        if record["run"] == c:
            lst.append(record)
    return lst

def rewrite_files(path, records, restored):
    c = latest_run(records)
    with path.open("w") as myfile:
        for record in records:
            test = (Path(record["dst"]), Path(record["src"]))
            print(test, test in restored, record["run"], c)
            if test in restored and record["run"] == c:
                continue
            myfile.write(json.dumps(record) + "\n")