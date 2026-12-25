import json

ALLOWED_PRIORITIES = {"low", "medium", "high"}
REQUIRED_ITEM_KEYS = {"task", "course", "due", "priority"}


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

        task_text = item["task"]
        course = item["course"]
        due = item["due"]
        priority = item["priority"]

        if not isinstance(task_text, str) or not task_text.strip():
            raise ValidationError(f"Task at index {index} missing valid 'task' string.")
        if not isinstance(course, str) or not course.strip():
            raise ValidationError(f"Task at index {index} missing valid 'course' string.")
        if due is not None and not isinstance(due, str):
            raise ValidationError(f"Task at index {index} 'due' must be string or null.")
        if not isinstance(priority, str) or priority not in ALLOWED_PRIORITIES:
            raise ValidationError(f"Task at index {index} invalid 'priority': {priority!r}")

        validated_tasks.append(
            {
                "task": task_text.strip(),
                "course": course.strip(),
                "due": due.strip() if isinstance(due, str) else None,
                "priority": priority,
            }
        )

    return {"tasks": validated_tasks}