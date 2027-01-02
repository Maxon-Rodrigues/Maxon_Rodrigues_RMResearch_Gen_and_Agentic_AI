from api_connector import call_llm
from log import write_trace
from prompt_loader import build_rag_messages, load_prompt
from retriever import retrieve_top_k
from validator import REFUSAL_PHRASE, ValidationError, validate_grounded_response


def answer_rag(
    query,
    vector_store,
    top_k=3,
    min_score=None,
    model="gpt-6-luna",
    llm_fn=call_llm,
    trace_path=None,
):
    chunks = retrieve_top_k(query, vector_store, top_k=top_k, min_score=min_score)
    if not chunks:
        result = {
            "query": query,
            "answer": REFUSAL_PHRASE,
            "chunks": [],
            "grounded": False,
            "citations": [],
        }
        if trace_path:
            write_trace({"stage": "rag", "query": query, "status": "no_context", **result}, trace_path)
        return result

    system_prompt = load_prompt("prompts\\rag_prompt")
    messages = build_rag_messages(system_prompt, query, chunks)
    raw_answer = llm_fn(messages, model=model)

    try:
        validation = validate_grounded_response(raw_answer, chunks)
    except ValidationError as exc:
        validation = {"grounded": False, "citations": [], "text": f"{REFUSAL_PHRASE} ({exc})"}

    result = {
        "query": query,
        "answer": validation["text"],
        "chunks": chunks,
        "grounded": validation["grounded"],
        "citations": validation["citations"],
    }
    if trace_path:
        write_trace(
            {
                "stage": "rag",
                "query": query,
                "top_k": top_k,
                "min_score": min_score,
                "retrieved_ids": [c["id"] for c in chunks],
                "scores": [round(c["score"], 4) for c in chunks],
                "grounded": result["grounded"],
                "citations": result["citations"],
                "answer": result["answer"],
            },
            trace_path,
        )
    return result