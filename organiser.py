"""
Auto File Organiser
--------------------
Scans a target folder and moves files into categorised subfolders
(Images/, Docs/, Code/, Videos/, Others/) based on file extension.

Logs every move to moves.txt in the target folder.

Usage:
    python organiser.py <folder_path>

Example:
    python organiser.py "C:/Users/you/Downloads"
    python organiser.py ~/Downloads
"""

import os
import sys
import shutil
from pathlib import Path
from datetime import datetime

# Map file extensions to category folders.
EXTENSION_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".heic"],
    "Docs": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".xls", ".ppt", ".pptx", ".csv"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".json", ".ipynb"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm"],
}


def get_category(extension: str) -> str:
    """Return the category folder name for a given file extension."""
    extension = extension.lower()
    for category, extensions in EXTENSION_MAP.items():
        if extension in extensions:
            return category
    return "Others"


def organise_folder(target_folder: str) -> None:
    target_path = Path(target_folder)

    if not target_path.exists():
        print(f"Error: the folder '{target_folder}' does not exist. Check the path and try again.")
        return

    if not target_path.is_dir():
        print(f"Error: '{target_folder}' is not a folder.")
        return

    print(f"Scanning folder: {target_path.resolve()}")

    log_entries = []
    moved_count = 0
    skipped_count = 0

    # Only look at files directly in the folder, not subfolders we just created.
    try:
        items = list(target_path.iterdir())
    except PermissionError:
        print("Error: permission denied while reading this folder.")
        return

    for item in items:
        try:
            if item.is_dir():
                # Don't move folders, and don't recurse into category folders we made.
                continue

            extension = item.suffix  # e.g. ".pdf"

            if extension == "":
                category = "Others"
                print(f"  '{item.name}' has no extension — sorting into Others/")
            else:
                category = get_category(extension)

            category_path = target_path / category
            os.makedirs(category_path, exist_ok=True)

            destination = category_path / item.name

            # Handle filename collisions instead of overwriting.
            if destination.exists():
                stem = item.stem
                counter = 1
                while destination.exists():
                    destination = category_path / f"{stem}_{counter}{extension}"
                    counter += 1

            shutil.move(str(item), str(destination))
            moved_count += 1
            log_line = f"{datetime.now().isoformat(timespec='seconds')} | MOVED | {item.name} -> {category}/{destination.name}"
            log_entries.append(log_line)
            print(f"  Moved: {item.name} -> {category}/")

        except PermissionError:
            skipped_count += 1
            print(f"  Skipped (permission denied): {item.name}")
            log_entries.append(f"{datetime.now().isoformat(timespec='seconds')} | SKIPPED (permission denied) | {item.name}")
        except OSError as e:
            skipped_count += 1
            print(f"  Skipped (error: {e}): {item.name}")
            log_entries.append(f"{datetime.now().isoformat(timespec='seconds')} | SKIPPED (error: {e}) | {item.name}")

    # Write the log file.
    log_path = target_path / "moves.txt"
    try:
        with open(log_path, "a", encoding="utf-8") as log_file:
            log_file.write(f"\n--- Run on {datetime.now().isoformat(timespec='seconds')} ---\n")
            for entry in log_entries:
                log_file.write(entry + "\n")
    except OSError as e:
        print(f"Warning: could not write log file ({e}).")

    print(f"\nDone. Moved {moved_count} file(s), skipped {skipped_count}.")
    print(f"Log written to: {log_path}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python organiser.py <folder_path>")
        print('Example: python organiser.py "C:/Users/you/Downloads"')
        sys.exit(1)

    target_folder = sys.argv[1]
    organise_folder(target_folder)


if __name__ == "__main__":
    main()
