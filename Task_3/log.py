import json
import os
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TRACE_PATH = os.path.join(BASE_DIR, "trace.jsonl")


def write_trace(event, trace_path=DEFAULT_TRACE_PATH):
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        **event,
    }
    with open(trace_path, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")