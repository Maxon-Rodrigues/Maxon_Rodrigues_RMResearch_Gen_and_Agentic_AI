import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROMPTS_DIR = os.path.join(BASE_DIR, "prompts")


def load_prompt(name):
    path = os.path.join(PROMPTS_DIR, name + ".txt")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Prompt file not found: {path}")
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def build_messages(system_prompt, user_input, tag="academic_notes"):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"<{tag}>\n{user_input}\n</{tag}>"},
    ]


def build_rag_messages(system_prompt, query, chunks):
    formatted_chunks = []
    for idx, item in enumerate(chunks, start=1):
        formatted_chunks.append(
            f"[{idx}] (id={item['id']}, source={item['source']}, score={item['score']:.4f})\n{item['text']}"
        )
    context_block = "\n\n".join(formatted_chunks)
    user_input = (
        f"<retrieved_context>\n{context_block}\n</retrieved_context>\n\n"
        f"<question>\n{query}\n</question>"
    )
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input},
    ]