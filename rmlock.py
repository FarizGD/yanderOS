import os

SCENES_DIR = "./scenes"

def remove_locks():
    if not os.path.exists(SCENES_DIR):
        print("scenes folder not found.")
        return

    removed = 0

    for file in os.listdir(SCENES_DIR):
        if file.endswith(".json.lock"):
            path = os.path.join(SCENES_DIR, file)
            try:
                os.remove(path)
                removed += 1
                print(f"removed: {file}")
            except Exception as e:
                print(f"failed to remove {file}: {e}")

    if removed == 0:
        print("no lock files found.")
    else:
        print(f"\n{removed} lock file(s) removed.")

if __name__ == "__main__":
    remove_locks()

