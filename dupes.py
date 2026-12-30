from pathlib import Path
import hashlib


def filter_groups(groups):
    new_groups = {}
    for group in groups:
        if len(groups[group]) > 1:
            new_groups[group] = groups[group]
    return new_groups


def group_by_size(folder):
    if not folder.is_dir():
        raise ValueError("Not a real directory!")

    sizes = {}
    for i in folder.iterdir():
        if not i.is_file() or i.stem.startswith("."):
            continue
        size = i.stat().st_size
        if size in sizes:
            sizes[size].append(i)
        else:
            sizes[size] = [i]

    return filter_groups(sizes)


def hash_file(path):
    with path.open("rb") as myfile:
        obj = hashlib.sha256()
        while True:
            chunk = myfile.read(65536)
            if not chunk:
                break
            obj.update(chunk)
        return obj.hexdigest()


def hash_head(path):
    with path.open("rb") as file:
        obj = hashlib.sha256()
        chunk = file.read(65536)
        obj.update(chunk)
        return obj.hexdigest()


def find_duplicates(folder):
    potential = group_by_size(folder)
    dupes = []

    for size in potential:
        temp = {}
        for i in potential[size]:
            first64 = hash_head(i)
            if first64 in temp:
                temp[first64].append(i)
            else:
                temp[first64] = [i]

        items = []
        for key in temp:
            if len(temp[key]) > 1:
                items.extend(temp[key])

        temp = {}
        for item in items:
            everything = hash_file(item)
            if everything in temp:
                temp[everything].append(item)
            else:
                temp[everything] = [item]

        for key in temp:
            if len(temp[key]) > 1:
                dupes.append(temp[key])

    return dupes