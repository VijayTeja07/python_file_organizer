import os
import shutil
from datetime import datetime

SOURCE_DIR = "target_folder"
DEST_DIR = "organized"

# Ordered file types (THIS DEFINES THE ORDER)
FILE_CATEGORIES = [
    ("pdfs", [".pdf"]),
    ("ppts", [".ppt", ".pptx"]),
    ("documents", [".doc", ".docx", ".txt"]),
    ("images", [".jpg", ".jpeg", ".png"]),
    ("videos", [".mp4", ".mkv", ".avi"])
]

def get_category(ext):
    ext = ext.lower()
    for category, extensions in FILE_CATEGORIES:
        if ext in extensions:
            return category
    return "others"

def main():
    # Create base destination folder
    os.makedirs(DEST_DIR, exist_ok=True)

    # Create category folders
    for category, _ in FILE_CATEGORIES:
        os.makedirs(os.path.join(DEST_DIR, category), exist_ok=True)
    os.makedirs(os.path.join(DEST_DIR, "others"), exist_ok=True)

    # Get current date
    date = datetime.now().strftime("%Y-%m-%d")
    count = 1

    # Collect all files only (ignore folders)
    all_files = [
        f for f in os.listdir(SOURCE_DIR)
        if os.path.isfile(os.path.join(SOURCE_DIR, f))
    ]

    # Process files category by category (ORDER GUARANTEED)
    for category, extensions in FILE_CATEGORIES:
        # Filter files for this category (case-insensitive)
        category_files = [
            f for f in all_files
            if os.path.splitext(f)[1].lower() in extensions
        ]

        # Sort alphabetically
        category_files.sort(key=str.lower)

        for file in category_files:
            src = os.path.join(SOURCE_DIR, file)
            _, ext = os.path.splitext(file)

            new_name = f"{date}_{count:03d}{ext}"
            dst = os.path.join(DEST_DIR, category, new_name)

            shutil.move(src, dst)
            count += 1

            all_files.remove(file)

    # Remaining files go to "others"
    all_files.sort(key=str.lower)

    for file in all_files:
        src = os.path.join(SOURCE_DIR, file)
        _, ext = os.path.splitext(file)

        new_name = f"{date}_{count:03d}{ext}"
        dst = os.path.join(DEST_DIR, "others", new_name)

        shutil.move(src, dst)
        count += 1

main()