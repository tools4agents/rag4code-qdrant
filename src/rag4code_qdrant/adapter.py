from typing import Any, Dict, List, Optional
from rag4code.interfaces.vector_db import VectorDBInterface

class QdrantAdapter(VectorDBInterface):
    def __init__(self, host: str = "localhost", port: int = 6333, collection_name: str = "codebase", **kwargs):
        self.host = host
        self.port = port
        self.collection_name = collection_name
        print(f"DEBUG: QdrantAdapter инициализирован для {host}:{port}, коллекция: {collection_name}")

    def add_vectors(self, vectors: List[List[float]], metadata: List[Dict[str, Any]]) -> None:
        print(f"DEBUG: QdrantAdapter добавляет {len(vectors)} векторов")

    def search(self, vector: List[float], limit: int = 5) -> List[Dict[str, Any]]:
        print(f"DEBUG: QdrantAdapter ищет ближайшие векторы (limit={limit})")
        return [{"id": 1, "score": 0.99, "metadata": {"file": "example.py"}}]