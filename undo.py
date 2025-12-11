import os
import shutil

LOG_FILE = "log.txt"

def undo_last_operation():
    if not os.path.exists(LOG_FILE):
        print(" No log file found. Nothing to undo.")
        return

    moves = []

    with open(LOG_FILE, "r") as f:
        for line in f.readlines():
            if "-->" in line:
                old, new = line.strip().split(" --> ")
                moves.append((old, new))

    if not moves:
        print(" No moves recorded.")
        return

    for old_path, new_path in reversed(moves):
        if os.path.exists(new_path):
            folder = os.path.dirname(old_path)
            if not os.path.exists(folder):
                os.makedirs(folder)

            shutil.move(new_path, old_path)
            print(f"⏪ Restored: {os.path.basename(new_path)}")

    print("\n Undo completed! Everything is back where it was.")

if __name__ == "__main__":
    undo_last_operation()
