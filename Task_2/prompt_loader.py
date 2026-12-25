import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROMPTS_DIR = os.path.join(BASE_DIR, "prompts")


def load_prompt(name):
    path = os.path.join(PROMPTS_DIR, name+".txt")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Prompt file not found: {path}")
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def build_messages(system_prompt, user_input):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"<academic_notes>\n{user_input}\n</academic_notes>"},
    ]