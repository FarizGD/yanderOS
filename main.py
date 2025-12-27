import json
import os
import sys
import time
import random
import re

SCENES_DIR = "./scenes"
STATE_FILE = "./save.json"


# -------------------------
# Typing effect
# -------------------------
def type_print(text, delay=0.05):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()


# -------------------------
# Load / Save state
# -------------------------
def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return {"vars": {}}


def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


# -------------------------
# Chapter resolution (FIXED)
# -------------------------
def get_next_chapter():
    def chapter_number(filename):
        match = re.search(r'chapter(\d+)', filename.lower())
        return int(match.group(1)) if match else 9999

    files = [
        f for f in os.listdir(SCENES_DIR)
        if f.endswith(".json")
    ]

    files.sort(key=chapter_number)

    for f in files:
        lock = os.path.join(SCENES_DIR, f + ".lock")
        if not os.path.exists(lock):
            return f

    return None


def lock_chapter(filename):
    lock_path = os.path.join(SCENES_DIR, filename + ".lock")
    with open(lock_path, "w") as f:
        f.write("LOCKED\n")


# -------------------------
# Fake crash
# -------------------------
def fake_crash():
    glitches = [
        "SEGMENTATION FAULT",
        "MEMORY ACCESS VIOLATION",
        "UNHANDLED EXCEPTION",
        "SYSTEM THREAD ERROR"
    ]

    type_print("\n> END OF BINARY.")
    time.sleep(0.6)
    type_print(f"> {random.choice(glitches)}")
    time.sleep(0.6)
    type_print("> EXITING...\n")
    time.sleep(0.6)

    print("\n" * 80)
    os.system("cls" if os.name == "nt" else "clear")

    sys.exit(1)


# -------------------------
# VN Engine
# -------------------------
def run_chapter(chapter_file):
    with open(os.path.join(SCENES_DIR, chapter_file), "r") as f:
        data = json.load(f)

    state = load_state()
    scene_id = data["startScene"]

    while True:
        scene = data["scenes"][scene_id]

        # Print dialogue
        for line in scene.get("lines", []):
            text = line.format(**state["vars"])
            type_print(text)

        # END OF CHAPTER
        if not scene.get("choices"):
            save_state(state)
            lock_chapter(chapter_file)
            fake_crash()

        # Show choices
        for i, c in enumerate(scene["choices"], 1):
            print(f"{i}. {c['text']}")

        # Choice input
        while True:
            try:
                choice_idx = int(input("> ")) - 1
                if 0 <= choice_idx < len(scene["choices"]):
                    break
            except ValueError:
                pass

        choice = scene["choices"][choice_idx]
        os.system("cls" if os.name == "nt" else "clear")

        # Input capture
        if "input" in choice:
            value = ""
            while not value:
                value = input("> ").strip().title()
            state["vars"][choice["input"]] = value

        # Variable updates
        state["vars"].update(choice.get("set", {}))
        save_state(state)

        scene_id = choice["jump"]


# -------------------------
# Main entry
# -------------------------
def main():
    os.system("cls" if os.name == "nt" else "clear")

    next_chapter = get_next_chapter()

    if not next_chapter:
        type_print("....")
        time.sleep(3)
        type_print("Go away.")
        type_print("Just... leave me alone.")
        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")
        return

    run_chapter(next_chapter)


if __name__ == "__main__":
    main()

