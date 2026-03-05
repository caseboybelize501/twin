import chromadb
from chromadb.config import Settings
import numpy as np
from typing import List, Dict, Optional

class MemoryModel:
    def __init__(self, twin_id: str):
        self.client = chromadb.Client(Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=f"./chroma_db/{twin_id}"
        ))
        
        # Create collections
        self.episodic_collection = self.client.get_or_create_collection(
            name=f"twin_{twin_id}_episodic",
            metadata={"hnsw:space": "cosine"}
        )
        
        self.semantic_collection = self.client.get_or_create_collection(
            name=f"twin_{twin_id}_semantic",
            metadata={"hnsw:space": "cosine"}
        )
    
    def add_episode(self, embedding: np.ndarray, metadata: Dict):
        self.episodic_collection.add(
            embeddings=[embedding.tolist()],
            metadatas=[metadata],
            ids=[str(metadata["timestamp"])]
        )
    
    def retrieve_episodes(self, query_embedding: np.ndarray, n_results: int = 5) -> List:
        results = self.episodic_collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=n_results
        )
        return results["metadatas"][0] if results["metadatas"] else []