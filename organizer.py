import os
import shutil
from datetime import datetime

SOURCE_FOLDER = r"C:\Users\YourName\Downloads"   # <-- CHANGE THIS

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".c", ".cpp", ".java", ".html", ".css", ".js"],
}

LOG_FILE = "log.txt"

def write_log(old_path, new_path):
    with open(LOG_FILE, "a") as f:
        f.write(f"{old_path} --> {new_path}\n")

def organize_files():
    print(f"\n Organizing files from: {SOURCE_FOLDER}")

    with open(LOG_FILE, "a") as f:
        f.write(f"\n--- SESSION {datetime.now()} ---\n")

    for file in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, file)

        if os.path.isdir(file_path):
            continue

        file_ext = os.path.splitext(file)[1].lower()
        moved = False

        for folder, extensions in FILE_TYPES.items():
            if file_ext in extensions:
                target_folder = os.path.join(SOURCE_FOLDER, folder)

                if not os.path.exists(target_folder):
                    os.makedirs(target_folder)

                new_path = os.path.join(target_folder, file)
                shutil.move(file_path, target_folder)

                write_log(file_path, new_path)
                print(f"✔ Moved: {file} → {folder}")
                moved = True
                break

        if not moved:
            others_folder = os.path.join(SOURCE_FOLDER, "Others")

            if not os.path.exists(others_folder):
                os.makedirs(others_folder)

            new_path = os.path.join(others_folder, file)
            shutil.move(file_path, others_folder)

            write_log(file_path, new_path)
            print(f"✔ Moved: {file} → Others")

    print("\n Done! Your folder has been organized.")
    print(" You can undo anytime using undo.py")

if __name__ == "__main__":
    organize_files()
