import logging
from typing import List, Dict, Any
from backend.retrieval.faiss_store import FAISSStore
from backend.ingestion.embedding_generator import EmbeddingGenerator

logger = logging.getLogger(__name__)

class FAISSRetriever:
    """
    Semantic retrieval module using FAISS.
    """
    def __init__(self, faiss_store: FAISSStore, embedding_generator: EmbeddingGenerator):
        self.store = faiss_store
        self.embedding_generator = embedding_generator
        
    def retrieve(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Embeds the query and searches the FAISS index.
        """
        if self.store.index.ntotal == 0:
            logger.warning("FAISS index is empty. Returning no results.")
            return []
            
        try:
            # Generate embedding for the query
            query_embedding = self.embedding_generator.generate_embeddings([query])[0]
            
            # Search FAISS store
            raw_results = self.store.search(query_embedding, top_k=top_k)
            
            formatted_results = []
            for metadata, score in raw_results:
                formatted_results.append({
                    "chunk_id": metadata.get("chunk_id", ""),
                    "document_name": metadata.get("document_name", "Unknown"),
                    "page_number": metadata.get("page_number", 0),
                    "chunk_text": metadata.get("chunk_text", ""),
                    "score": float(score),
                    "retrieval_method": "faiss"
                })
                
            return formatted_results
        except Exception as e:
            logger.error(f"Error during FAISS retrieval: {e}")
            return []
