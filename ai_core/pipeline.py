from typing import List, Dict

from .embeddings import EmbeddingModelRegistry
from .vector_store import VectorStore


class SemanticSearchPipeline:
    """
    Orchestrates embedding + vector search.
    Future roadmap:
        - add re-rankers (cross-encoders, RAG chains)
        - integrate trust + provenance signals
        - allow per-tenant knowledge boundaries
    """

    def __init__(self, registry: EmbeddingModelRegistry, store: VectorStore):
        self.registry = registry
        self.store = store

    def ingest(self, item: Dict) -> None:
        model = self.registry.default()
        vector = model.embed(item.get("description", ""))
        self.store.add(item["id"], vector, item)

    def search(self, query: str, top_k: int = 5):
        model = self.registry.default()
        query_vector = model.embed(query)
        return self.store.search(query_vector, top_k=top_k)


