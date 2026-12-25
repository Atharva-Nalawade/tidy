import shutil

def safe_destination(destination, reserved=None):
    # return like the safe path
    c = 1
    if reserved is None:
        reserved = set()
    name = destination.stem
    while destination.exists() or destination in reserved:
        new_name = f"{name} ({c}){destination.suffix}"
        destination = destination.parent / new_name
        c += 1
    return destination

def move(source, destination):
    safe = safe_destination(destination)
    safe.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(source, safe)
    return safe

def restore(source, destination):
    if not source.is_file() or destination.exists(): return False
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(source, destination)
    return True
    
