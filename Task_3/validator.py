import json
import re

ALLOWED_PRIORITIES = {"low", "medium", "high"}
REQUIRED_ITEM_KEYS = {"task", "course", "due", "priority"}
REFUSAL_PHRASE = "I do not have enough information in the retrieved context."


class ValidationError(Exception):
    pass


def validate_todo(raw_text):
    cleaned = raw_text.strip()
    try:
        payload = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise ValidationError(f"Malformed JSON: {exc}") from exc

    if not isinstance(payload, dict) or set(payload.keys()) != {"tasks"}:
        raise ValidationError("Top-level JSON must be an object with exact key 'tasks'.")

    tasks = payload["tasks"]
    if not isinstance(tasks, list) or len(tasks) == 0:
        raise ValidationError("'tasks' must be a non-empty list.")

    validated_tasks = []
    for index, item in enumerate(tasks):
        if not isinstance(item, dict):
            raise ValidationError(f"Task at index {index} must be an object.")
        if set(item.keys()) != REQUIRED_ITEM_KEYS:
            raise ValidationError(
                f"Task at index {index} has invalid keys: {sorted(item.keys())}"
            )
        priority = item["priority"]
        if not isinstance(priority, str) or priority not in ALLOWED_PRIORITIES:
            raise ValidationError(f"Task at index {index} invalid 'priority': {priority!r}")
        validated_tasks.append(item)

    return {"tasks": validated_tasks}


def validate_grounded_response(raw_text, chunks, refusal_phrase=REFUSAL_PHRASE):
    cleaned = (raw_text or "").strip()
    if not cleaned:
        raise ValidationError("Empty response from LLM.")

    if not chunks:
        if refusal_phrase.lower() not in cleaned.lower():
            raise ValidationError("Answered without retrieved context.")
        return {"grounded": False, "citations": [], "text": cleaned}

    citations = sorted({int(m) for m in re.findall(r"\[(\d+)\]", cleaned)})
    invalid = [c for c in citations if c < 1 or c > len(chunks)]
    if invalid:
        raise ValidationError(f"Citation indices out of range: {invalid}")

    return {"grounded": True, "citations": citations, "text": cleaned}