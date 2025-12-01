from dataclasses import dataclass
from typing import Dict, List


@dataclass
class EmbeddingModel:
    name: str
    dimension: int
    provider: str

    def embed(self, text: str) -> List[float]:
        """
        Placeholder embedding logic.
        Replace with a real provider (OpenAI, HuggingFace, local LLM etc.).
        """
        seed = sum(ord(c) for c in text)
        return [(seed % (i + 13)) / 100.0 for i in range(self.dimension)]


class EmbeddingModelRegistry:
    """
    Lightweight registry that keeps track of available embedding backends.
    In production this can become dynamic, configurable and multi-modal.
    """

    def __init__(self):
        self._models: Dict[str, EmbeddingModel] = {}
        self.register(
            EmbeddingModel(
                name="nexus-demo-mini",
                dimension=32,
                provider="synthetic",
            )
        )

    def register(self, model: EmbeddingModel) -> None:
        self._models[model.name] = model

    def get(self, name: str) -> EmbeddingModel:
        if name not in self._models:
            raise KeyError(f"Embedding model '{name}' is not registered yet.")
        return self._models[name]

    def default(self) -> EmbeddingModel:
        # today we just return the first synthetic model
        return next(iter(self._models.values()))


