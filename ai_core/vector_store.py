from typing import List, Tuple


class VectorStore:
    """
    Super lightweight in-memory vector store placeholder.
    Later this can connect to Milvus, Pinecone, Weaviate, pgvector or custom infra.
    """

    def __init__(self):
        self._vectors: List[Tuple[str, List[float], dict]] = []

    def add(self, item_id: str, vector: List[float], metadata: dict) -> None:
        self._vectors.append((item_id, vector, metadata))

    def search(self, query_vector: List[float], top_k: int = 5):
        """
        Returns dummy matches with pseudo cosine similarity.
        """
        if not self._vectors:
            return []

        def score(vec: List[float]) -> float:
            # not real cosine similarity, just a placeholder heuristic
            numerator = sum(a * b for a, b in zip(query_vector, vec))
            denominator = (
                (sum(a * a for a in query_vector) ** 0.5)
                * (sum(b * b for b in vec) ** 0.5)
                + 1e-9
            )
            return numerator / denominator

        ranked = sorted(
            ((item_id, metadata, score(vec)) for item_id, vec, metadata in self._vectors),
            key=lambda row: row[2],
            reverse=True,
        )
        return ranked[:top_k]


