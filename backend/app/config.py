from pydantic import BaseModel
import os


class NexusSettings(BaseModel):
    env: str = os.getenv("NEXUS_ENV", "local")
    default_embedding_model: str = "nexus-demo-mini"


settings = NexusSettings()


