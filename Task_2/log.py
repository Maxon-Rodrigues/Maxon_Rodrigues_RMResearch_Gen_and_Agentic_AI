import json
import os
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TRACE_PATH = os.path.join(BASE_DIR, "trace.jsonl")


def write_trace(event):
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        **event,
    }
    with open(TRACE_PATH, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")