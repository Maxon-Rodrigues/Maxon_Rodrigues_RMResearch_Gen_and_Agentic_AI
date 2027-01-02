import os
from embeddings import embed_texts
from rag import answer_rag
from retriever import chunk_documents
from vector_store import InMemoryVectorStore

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCS_DIR = os.path.join(BASE_DIR, "text")
RAG_TRACE_PATH = os.path.join(BASE_DIR, "rag_trace.jsonl")


def load_store():
    docs = []
    for fname in sorted(os.listdir(DOCS_DIR)):
        if fname.endswith(".txt"):
            path = os.path.join(DOCS_DIR, fname)
            with open(path, "r", encoding="utf-8") as handle:
                docs.append({"source": fname, "text": handle.read()})

    chunks = chunk_documents(docs)
    vectors = embed_texts([c["text"] for c in chunks])
    for chunk, vec in zip(chunks, vectors):
        chunk["embedding"] = vec

    store = InMemoryVectorStore()
    store.add(chunks)
    return store


def print_exp(title, res):
    print(f"\n=== {title} ===")
    print("Query:", res["query"])
    print("Retrieved:", [(c["id"], round(c["score"], 3)) for c in res["chunks"]])
    print("Grounded:", res["grounded"], "| Citations:", res["citations"])
    print("Answer:", res["answer"])


def parse_int(prompt_text, default):
    raw = input(prompt_text).strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def parse_float(prompt_text, default=None):
    raw = input(prompt_text).strip()
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def run_interactive_mode(store):
    print("\nInteractive RAG mode (type 'exit' or 'quit' to stop).")
    while True:
        query = input("\nEnter your question: ").strip()
        if not query:
            print("Question cannot be empty.")
            continue
        if query.lower() in {"exit", "quit"}:
            break

        top_k = parse_int("top_k [default 2]: ", 2)
        min_score = parse_float("min_score threshold [default none]: ", None)

        res = answer_rag(
            query,
            store,
            top_k=top_k,
            min_score=min_score,
            trace_path=RAG_TRACE_PATH,
        )
        print_exp("Custom Query", res)


def run_experiments(store):
    print_exp(
        "Exp 1: Semantic vs Keyword",
        answer_rag(
            "Which neural network breakthrough sparked modern AI generators, and what tools make songs from prompts?",
            store,
            top_k=2,
            trace_path=RAG_TRACE_PATH,
        ),
    )

    print_exp(
        "Exp 2: Grounded Answer",
        answer_rag(
            "What environmental impacts of data centers are mentioned?",
            store,
            top_k=2,
            trace_path=RAG_TRACE_PATH,
        ),
    )

    print_exp(
        "Exp 3: Failure Case (Missing Knowledge / Threshold Refusal)",
        answer_rag(
            "What is the licensing cost of Adobe Firefly for enterprise teams?",
            store,
            top_k=2,
            min_score=0.55,
            trace_path=RAG_TRACE_PATH,
        ),
    )

    q4 = "How do generative models learn, and what risks come from relying on their outputs?"
    print_exp(
        "Exp 4a: Lower Retrieval Coverage (top_k=1)",
        answer_rag(q4, store, top_k=1, trace_path=RAG_TRACE_PATH),
    )
    print_exp(
        "Exp 4b: Higher Retrieval Coverage (top_k=3)",
        answer_rag(q4, store, top_k=3, trace_path=RAG_TRACE_PATH),
    )


def main():
    store = load_store()
    mode = input("Run mode [1 = interactive user input, 2 = all 4 required demos]: ").strip()

    if mode == "2":
        run_experiments(store)
    else:
        run_interactive_mode(store)


if __name__ == "__main__":
    main()
