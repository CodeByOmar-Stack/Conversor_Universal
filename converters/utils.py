import os

SUPPORTED_FORMATS = {
    "image": [".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif", ".icon"],
    "audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "video": [".mp4", ".avi", ".mov", ".mkv", ".webm"],
    "document": [".pdf", ".docx", ".txt", ".md"],
    "archive": [".zip", ".tar", ".gz"]
}

def get_file_extension(filepath: str) -> str:
    _, ext = os.path.splitext(filepath)
    return ext.lower()

def get_file_category(filepath: str) -> str:
    ext = get_file_extension(filepath)
    for category, extensions in SUPPORTED_FORMATS.items():
        if ext in extensions:
            return category
    return "unknown"

def get_supported_target_formats(category: str) -> list:
    return SUPPORTED_FORMATS.get(category, [])
