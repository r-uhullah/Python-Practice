import json
from pathlib import Path

folder = Path("learnjson.json")

data = {
    "project": "Markov Chatbot",
    "version": 2,
    "active": True,
    "tags": ["nlp", "python"],
    "notes": None,
}

if folder.exists():
    with open(folder, "r", encoding="utf-8") as file:
        loaded_json = json.load(file)
        print(loaded_json)

else:
    loaded_json = []

with open(folder, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
