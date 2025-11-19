import json
import os

class LongTermMemory:
    """
    Optional persistent memory module.
    Stored as simple JSON file to avoid conflict with existing logic.
    """

    FILE = "memory_store.json"

    def __init__(self):
        if not os.path.exists(self.FILE):
            with open(self.FILE, "w") as f:
                json.dump({"facts": []}, f)

    def add_fact(self, text: str):
        data = self._load()
        data["facts"].append(text)
        self._save(data)

    def get_facts(self):
        return self._load().get("facts", [])

    def _load(self):
        with open(self.FILE, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(self.FILE, "w") as f:
            json.dump(data, f, indent=2)
