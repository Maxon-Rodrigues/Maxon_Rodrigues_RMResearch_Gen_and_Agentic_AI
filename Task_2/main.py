from api_connector import call_llm
from log import write_trace
from prompt_loader import build_messages, load_prompt
from validator import ValidationError, validate_todo



def extract_todo(
    prompt_name,
    notes,
    max_retries = 2,
    transport = call_llm,
):
    system_prompt = load_prompt(prompt_name)
    messages = build_messages(system_prompt, notes)
    last_error = ""

    for attempt in range(1, max_retries + 2):
        raw_response = ""
        try:
            raw_response = transport(messages)
            validated = validate_todo(raw_response)
            write_trace(
                {
                    "prompt_name": prompt_name,
                    "attempt": attempt,
                    "status": "valid",
                    "prompt": system_prompt,
                    "input": notes,
                    "raw_response": raw_response,
                    "error": None,
                }
            )
            return validated
        except (ValidationError, RuntimeError, Exception) as exc:
            last_error = type(exc).__name__ + ":" + str(exc)
            write_trace(
                {
                    "prompt_name": prompt_name,
                    "attempt": attempt,
                    "status": "invalid_or_failed",
                    "prompt": system_prompt,
                    "input": notes,
                    "raw_response": raw_response,
                    "error": last_error,
                }
            )

    raise RuntimeError("Failed after " + str(max_retries + 1)
                       + " attempts using " + prompt_name + "\n" + last_error)


def malformed_transport(*args):
    return "- Finish lab report\n- Study pointers (priority: urgent)"


def main():
    notes = input("Enter academic pending tasks: ").strip()
    if not notes:
        print("Input cannot be empty.")
        return

    mode = input("Run mode [1 = normal, 2 = all 4 required demos]: ").strip()

    if mode == "2":
        print("\n1. Valid extraction (using type_1):")
        print(extract_todo("type_1", notes))

        print("\n2 and 3. Malformed response and failure handling:")
        try:
            extract_todo("type_1", notes, max_retries=1, transport=malformed_transport)
        except RuntimeError as exc:
            print("Caught error explicitly:", exc)

        print("\n4. Prompt swap (using type_2):")
        print(extract_todo("type_2", notes))

        print("\n5. Non-determinism check (3 runs):")
        for i in range(3):
            print(extract_todo("type_1", notes))
            print()
    else:
        prompt_name = input("Enter prompt name [Either 1 or 2]: ").strip()
        prompt_name = "type_2" if prompt_name == "2" else "type_1"
        print("\nResult:")
        print(extract_todo(prompt_name, notes))


if __name__ == "__main__":
    main()
