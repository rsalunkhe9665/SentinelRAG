import logging
from typing import List, Dict, Any
from backend.retrieval.faiss_retriever import FAISSRetriever
from backend.retrieval.bm25_retriever import BM25Retriever

logger = logging.getLogger(__name__)

class HybridRetriever:
    """
    Hybrid retriever that fuses FAISS and BM25 results using Reciprocal Rank Fusion (RRF).
    """
    def __init__(self, faiss_retriever: FAISSRetriever, bm25_retriever: BM25Retriever):
        self.faiss_retriever = faiss_retriever
        self.bm25_retriever = bm25_retriever
        
    def retrieve(self, query: str, top_k: int = 5, rrf_k: int = 60) -> List[Dict[str, Any]]:
        """
        Executes both retrievers and merges results using RRF.
        
        Args:
            query (str): The search query.
            top_k (int): Number of final results to return.
            rrf_k (int): The RRF constant (standard is 60).
            
        Returns:
            List[Dict]: Ranked and merged results.
        """
        # Fetch more results individually to ensure a robust intersection
        fetch_k = max(top_k * 2, 10)
        
        faiss_results = self.faiss_retriever.retrieve(query, top_k=fetch_k)
        bm25_results = self.bm25_retriever.retrieve(query, top_k=fetch_k)
        
        # RRF Scoring Map: chunk_id -> dict with combined score and data
        rrf_scores = {}
        
        def apply_rrf(results):
            for rank, res in enumerate(results):
                chunk_id = res["chunk_id"]
                # RRF formula: 1 / (k + rank)
                score = 1.0 / (rrf_k + rank + 1) # rank is 0-indexed
                
                if chunk_id not in rrf_scores:
                    rrf_scores[chunk_id] = {
                        "score": 0.0,
                        "data": {
                            "chunk_id": res["chunk_id"],
                            "document_name": res["document_name"],
                            "page_number": res["page_number"],
                            "chunk_text": res["chunk_text"],
                            "retrieval_method": "hybrid"
                        }
                    }
                rrf_scores[chunk_id]["score"] += score

        apply_rrf(faiss_results)
        apply_rrf(bm25_results)
        
        # Sort by the new RRF score
        sorted_results = sorted(rrf_scores.values(), key=lambda x: x["score"], reverse=True)
        
        # Format output
        final_results = []
        for item in sorted_results[:top_k]:
            merged_res = item["data"].copy()
            merged_res["score"] = round(item["score"], 4)
            final_results.append(merged_res)
            
        logger.info(f"Hybrid retrieval completed. Returning {len(final_results)} chunks.")
        return final_results
