from embeddings import embed_query


def chunk_documents(docs):
    """docs: list of {'source': str, 'text': str}."""
    chunks = []
    for doc in docs:
        parts = [p.strip() for p in doc["text"].split("\n\n") if p.strip()]
        for i, part in enumerate(parts):
            chunks.append(
                {
                    "id": f"{doc['source']}#chunk{i}",
                    "source": doc["source"],
                    "text": part,
                }
            )
    return chunks


def retrieve_top_k(query, vector_store, embed_fn=embed_query, top_k=3, min_score=None):
    query_vec = embed_fn(query)
    hits = vector_store.search(query_vec, top_k=top_k)
    if min_score is not None:
        hits = [h for h in hits if h["score"] >= min_score]
    return hits