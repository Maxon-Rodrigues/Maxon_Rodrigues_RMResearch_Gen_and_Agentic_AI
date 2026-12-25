import os
from openai import OpenAI


def call_llm(messages, model = "gpt-6-luna"):
    system_instruction = ""
    user_content = ""
    for message in messages:
        if message["role"] == "system":
            system_instruction = message["content"]
        elif message["role"] == "user":
            user_content = message["content"]
    client = OpenAI(api_key=os.environ.get("ChatGPT_API_KEY"))
    response = client.responses.create(
        model=model,
        instructions=system_instruction,
        input=user_content,
    )
    return response.output_text or ""