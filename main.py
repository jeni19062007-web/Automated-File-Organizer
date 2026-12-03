
import os
import shutil
from pathlib import Path

# File categories and their extensions
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Python": [".py"],
    "Others": []
}


def get_category(file):
    extension = file.suffix.lower()

    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    if not destination.exists():
        return destination

    counter = 1

    while True:
        new_destination = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )

        if not new_destination.exists():
            return new_destination

        counter += 1


def organize_files(folder_path):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Error: The folder does not exist.")
        return

    print("\nStarting File Organization...\n")

    moved_count = 0

    for file in folder.iterdir():

        if file.is_file():

            category = get_category(file)

            category_folder = folder / category

            category_folder.mkdir(exist_ok=True)

            destination = category_folder / file.name

            destination = get_unique_path(destination)

            try:
                shutil.move(str(file), str(destination))

                print(f"Moved: {file.name} -> {category}")

                moved_count += 1

            except OSError as error:
                print(f"Could not move {file.name}: {error}")

    print("\n--------------------------------")
    print("FILE ORGANIZATION COMPLETED!")
    print("--------------------------------")
    print(f"Total files organized: {moved_count}")
    print("Your files are now arranged into folders.")


def main():
    print("===================================")
    print("      AUTOMATED FILE ORGANIZER")
    print("===================================")

    folder_path = input("\nEnter the folder path to organize: ").strip()
    folder_path = folder_path.strip('"')

    organize_files(folder_path)


if __name__ == "__main__":
    main()
