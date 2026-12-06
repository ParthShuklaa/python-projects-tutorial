"""
Project 05 - File Organizer with os & shutil
Learn: file system paths, os.listdir / os.path, shutil.move, dictionaries, safe "dry run" design.

Sorts files in a folder into sub-folders by type (Images, Documents, Videos...).
It runs in DRY RUN mode by default - it only PRINTS what it would do.

Run:  python organizer.py ~/Downloads            (preview only)
      python organizer.py ~/Downloads --apply    (actually move files)
      python organizer.py --demo                 (creates a sample folder to practise on)
"""

import argparse
import os
import shutil

# Edit this mapping to add your own categories or extensions
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx", ".csv", ".md"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".m4a", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".ipynb", ".js", ".html", ".css", ".json", ".cs", ".java"],
}
OTHER_FOLDER = "Others"  # files with unknown extensions go here


def category_for(filename):
    ext = os.path.splitext(filename)[1].lower()
    for folder, extensions in CATEGORIES.items():
        if ext in extensions:
            return folder
    return OTHER_FOLDER


def unique_path(path):
    """If 'report.pdf' already exists, return 'report (1).pdf' instead of overwriting."""
    base, ext = os.path.splitext(path)
    counter = 1
    while os.path.exists(path):
        path = f"{base} ({counter}){ext}"
        counter += 1
    return path


def organize(folder, apply=False):
    folder = os.path.expanduser(folder)
    if not os.path.isdir(folder):
        print(f"Folder not found: {folder}")
        return

    moved = {}
    for name in os.listdir(folder):
        src = os.path.join(folder, name)
        if not os.path.isfile(src) or name.startswith("."):
            continue  # skip sub-folders and hidden files

        target_dir = os.path.join(folder, category_for(name))
        dest = unique_path(os.path.join(target_dir, name))

        if apply:
            os.makedirs(target_dir, exist_ok=True)
            shutil.move(src, dest)
        print(f"{'MOVED' if apply else 'WOULD MOVE'}: {name} -> {os.path.relpath(dest, folder)}")
        moved[category_for(name)] = moved.get(category_for(name), 0) + 1

    print("\nSummary:", moved if moved else "nothing to organize")
    if not apply and moved:
        print("This was a dry run. Add --apply to really move the files.")


def make_demo(folder="demo_downloads"):
    os.makedirs(folder, exist_ok=True)
    for name in ["holiday.jpg", "resume.pdf", "song.mp3", "notes.txt", "backup.zip",
                 "script.py", "clip.mp4", "mystery.xyz"]:
        open(os.path.join(folder, name), "w").close()
    print(f"Created sample files in '{folder}'. Now run: python organizer.py {folder}")
    return folder


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sort files into folders by type")
    parser.add_argument("folder", nargs="?", help="folder to organize")
    parser.add_argument("--apply", action="store_true", help="actually move files")
    parser.add_argument("--demo", action="store_true", help="create a sample folder")
    args = parser.parse_args()

    if args.demo:
        make_demo()
    elif args.folder:
        organize(args.folder, apply=args.apply)
    else:
        parser.print_help()
