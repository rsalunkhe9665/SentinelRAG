import logging
from typing import List, Dict, Any
from backend.retrieval.bm25_store import BM25Store

logger = logging.getLogger(__name__)

class BM25Retriever:
    """
    Lexical retrieval module using BM25.
    """
    def __init__(self, bm25_store: BM25Store):
        self.store = bm25_store
        
    def retrieve(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Searches the BM25 index for keyword matches.
        """
        if self.store.bm25 is None or not self.store.corpus_data:
            logger.warning("BM25 index is empty. Returning no results.")
            return []
            
        try:
            raw_results = self.store.search(query, top_k=top_k)
            
            formatted_results = []
            for metadata, score in raw_results:
                formatted_results.append({
                    "chunk_id": metadata.get("chunk_id", ""),
                    "document_name": metadata.get("document_name", "Unknown"),
                    "page_number": metadata.get("page_number", 0),
                    "chunk_text": metadata.get("chunk_text", ""),
                    "score": float(score),
                    "retrieval_method": "bm25"
                })
                
            return formatted_results
        except Exception as e:
            logger.error(f"Error during BM25 retrieval: {e}")
            return []
