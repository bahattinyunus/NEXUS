from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

from ai_core import EmbeddingModelRegistry, SemanticSearchPipeline, VectorStore


class KnowledgeItem(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    source: Optional[str] = None  # book, paper, url, sensor, etc.
    tags: List[str] = []


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


class SearchResult(BaseModel):
    items: List[KnowledgeItem]
    # conceptual score – later will come from vector similarity
    scores: List[float]


registry = EmbeddingModelRegistry()
vector_store = VectorStore()
pipeline = SemanticSearchPipeline(registry=registry, store=vector_store)


app = FastAPI(
    title="NEXUS Backend Node",
    description=(
        "Cognitive Knowledge OS backend. "
        "This node exposes APIs for ingesting, searching and reasoning over hybrid knowledge spaces."
    ),
    version="0.1.0-alpha",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["meta"])
async def health():
    return {
        "status": "online",
        "mode": "prototype",
        "message": "NEXUS node is warming up. The hive is not yet fully awake.",
    }


@app.post("/search/semantic", response_model=SearchResult, tags=["search"])
async def semantic_search(payload: SearchRequest):
    """
    Placeholder semantic search endpoint.

    In the future this will:
    - encode the query with an embedding model,
    - search a vector store,
    - rank results with a reasoning layer.
    """
    matches = pipeline.search(payload.query, top_k=payload.top_k)

    items: List[KnowledgeItem] = []
    scores: List[float] = []
    for item_id, metadata, score in matches:
        items.append(
            KnowledgeItem(
                id=item_id,
                title=metadata.get("title", "Untitled Knowledge Atom"),
                description=metadata.get("description"),
                source=metadata.get("source"),
                tags=metadata.get("tags", []),
            )
        )
        scores.append(score)

    return SearchResult(items=items, scores=scores)


@app.post("/ingest/item", response_model=KnowledgeItem, tags=["ingest"])
async def ingest_item(item: KnowledgeItem):
    """
    Ingest a single knowledge item into the local node.

    Roadmap:
    - persist into the Data Lake
    - push into the vector index
    - emit an event onto the NEXUS event bus
    """
    pipeline.ingest(item.model_dump())
    return item


@app.get("/vision", tags=["meta"])
async def vision():
    """
    Returns the high-level manifesto of this node.
    Useful for dashboards and self-describing infrastructure.
    """
    return {
        "code": "NEXUS: The Cognitive Knowledge Fabric",
        "epoch": 2030,
        "principles": [
            "Knowledge is dynamic, not static.",
            "Nodes are autonomous, but aligned.",
            "Search should feel like telepathy, not paperwork.",
        ],
    }


