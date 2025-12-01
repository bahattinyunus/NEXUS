"""
NEXUS AI Core
--------------

This package holds the cognitive substrate of a NEXUS node.
It will evolve into:
    - multi-modal embedding pipelines
    - autonomous retraining and alignment loops
    - self-healing knowledge synchronization agents
"""

from .embeddings import EmbeddingModelRegistry
from .vector_store import VectorStore
from .pipeline import SemanticSearchPipeline

__all__ = [
    "EmbeddingModelRegistry",
    "VectorStore",
    "SemanticSearchPipeline",
]


