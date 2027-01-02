import os
from openai import OpenAI

DEFAULT_EMBEDDING_MODEL = "text-embedding-3-small"


def get_client():
    api_key = os.environ.get("ChatGPT_API_KEY")
    if not api_key:
        raise RuntimeError("Missing ChatGPT_API_KEY environment variable.")
    return OpenAI(api_key=api_key)


def embed_texts(texts, model=DEFAULT_EMBEDDING_MODEL):
    if not texts:
        return []
    client = get_client()
    response = client.embeddings.create(model=model, input=texts)
    return [item.embedding for item in response.data]


def embed_query(query, model=DEFAULT_EMBEDDING_MODEL):
    vectors = embed_texts([query], model=model)
    return vectors[0]