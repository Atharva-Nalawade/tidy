from pathlib import Path
import shutil

sandbox = Path("sandbox")

rules = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",
    ".heic": "Images",
    ".pdf": "Docs",
    ".docx": "Docs",
    ".doc": "Docs",
    ".txt": "Docs",
    ".md": "Docs",
    ".pptx": "Docs",
    ".xlsx": "Docs",
    ".py": "Code",
    ".js": "Code",
    ".java": "Code",
    ".cpp": "Code",
    ".c": "Code",
    ".html": "Code",
    ".css": "Code",
    ".mp3": "Audio",
    ".wav": "Audio",
    ".m4a": "Audio",
    ".mp4": "Video",
    ".mov": "Video",
    ".mkv": "Video",
    ".zip": "Archives",
    ".rar": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    ".dmg": "Installers",
    ".exe": "Installers",
    ".pkg": "Installers"
}

for item in sandbox.iterdir():
    if item.is_file():
        
        destination = sandbox / rules.get(item.suffix.lower(), "Other") / item.name
        
        destination.parent.mkdir(parents=True, exist_ok=True)
        c = 1

        while destination.exists():
            new_name = f"{item.stem} ({c}){item.suffix}"
            destination = destination.parent / new_name
            c+=1
        
        shutil.move(item, destination)
        print(f"{item.name} -> {destination}")