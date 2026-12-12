from pathlib import Path

sandbox = Path("sandbox")

for item in sandbox.iterdir():
    if item.is_file():
        print(f"{item.name} : {item.suffix}")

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
        print(f"{item.name} -> {destination}")