import numpy as np


class InMemoryVectorStore:
    def __init__(self):
        self.records = []

    def add(self, records):
# Each record is of the form
# {'id': str, 'source': str, 'text': str, 'embedding': list[float]}
        for rec in records:
            vec = np.asarray(rec["embedding"], dtype=np.float32)
            norm = np.linalg.norm(vec)
            normed = vec / norm if norm > 0 else vec
            self.records.append(
                {
                    "id": rec["id"],
                    "source": rec["source"],
                    "text": rec["text"],
                    "embedding": normed,
                }
            )

    def search(self, query_embedding, top_k=3):
        if not self.records:
            return []

        q = np.asarray(query_embedding, dtype=np.float32)
        q_norm = np.linalg.norm(q)
        if q_norm > 0:
            q = q / q_norm

        matrix = np.vstack([r["embedding"] for r in self.records])
        scores = matrix @ q
        ranked_indices = np.argsort(-scores)[:top_k]

        results = []
        for idx in ranked_indices:
            rec = self.records[int(idx)]
            results.append(
                {
                    "id": rec["id"],
                    "source": rec["source"],
                    "text": rec["text"],
                    "score": float(scores[int(idx)]),
                }
            )
        return results