import json
from datetime import datetime

LOG = "logs.jsonl"

def logg(data: dict):
    try:
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            **data
        }

        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")

    except Exception as e:
        print("Logging failed:", e)
        # Do NOT raise
