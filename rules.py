
RULES = {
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

def get_category(path):
    return RULES.get(path.suffix.lower(), "Other")
