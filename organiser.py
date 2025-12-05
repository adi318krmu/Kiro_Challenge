import os
import shutil
from pathlib import Path

DOWNLOADS_PATH = Path(os.path.join(os.path.expanduser("~"), "Downloads"))

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Music": [".mp3", ".wav", ".flac", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
}

def create_folder(folder_path: Path):
    if not folder_path.exists():
        folder_path.mkdir(parents=True, exist_ok=True)

def get_category(extension: str) -> str:
    extension = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"

def organize_downloads(downloads_path: Path):
    if not downloads_path.exists():
        print(f"Downloads folder not found: {downloads_path}")
        return

    print(f"Organizing: {downloads_path}")

    for category in list(FILE_CATEGORIES.keys()) + ["Others"]:
        create_folder(downloads_path / category)

    for item in downloads_path.iterdir():
        if item.is_dir() and item.name in list(FILE_CATEGORIES.keys()) + ["Others"]:
            continue

        if item.is_file():
            extension = item.suffix
            category = get_category(extension)

            target_folder = downloads_path / category
            target_path = target_folder / item.name

            if target_path.exists():
                base = item.stem
                ext = item.suffix
                counter = 1
                while True:
                    new_name = f"{base}_{counter}{ext}"
                    new_target = target_folder / new_name
                    if not new_target.exists():
                        target_path = new_target
                        break
                    counter += 1

            shutil.move(str(item), str(target_path))
            print(f"Moved: {item.name} → {category}")

    print("✅ Done! Downloads is organized.")

if __name__ == "__main__":
    organize_downloads(DOWNLOADS_PATH)
