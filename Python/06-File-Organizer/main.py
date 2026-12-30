from pathlib import Path
import shutil

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".webp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".xlsx", ".csv"},
    "Audio": {".mp3", ".wav", ".m4a"},
    "Video": {".mp4", ".mov", ".mkv"},
    "Archives": {".zip", ".rar", ".7z"},
}

def category_for(path: Path) -> str:
    return next((name for name, extensions in CATEGORIES.items() if path.suffix.lower() in extensions), "Other")

def organize(folder: Path) -> int:
    if not folder.is_dir():
        raise NotADirectoryError(folder)
    moved = 0
    for item in folder.iterdir():
        if not item.is_file() or item.name == Path(__file__).name:
            continue
        destination_dir = folder / category_for(item)
        destination_dir.mkdir(exist_ok=True)
        destination = destination_dir / item.name
        counter = 1
        while destination.exists():
            destination = destination_dir / f"{item.stem}_{counter}{item.suffix}"
            counter += 1
        shutil.move(str(item), str(destination))
        moved += 1
    return moved

if __name__ == "__main__":
    target = Path(input("Folder to organize: ").strip()).expanduser()
    try:
        print(f"Moved {organize(target)} files.")
    except (OSError, NotADirectoryError) as error:
        print("Could not organize folder:", error)
