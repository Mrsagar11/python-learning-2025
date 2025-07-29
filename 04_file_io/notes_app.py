import json
import os

FILENAME = "notes.json"

def save_notes(notes):
    with open(FILENAME, "w") as f:
        json.dump(notes, f, indent=2)

def load_notes():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        return json.load(f)

if __name__ == "__main__":
    current = load_notes()
    current.append({"title": "Study Plan", "content": "Practice OOP concepts"})
    save_notes(current)
    print("Notes saved successfully.")
