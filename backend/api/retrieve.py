import logging
from pydantic import BaseModel
from fastapi import APIRouter, Request, HTTPException
from backend.retrieval.faiss_retriever import FAISSRetriever
from backend.retrieval.bm25_retriever import BM25Retriever
from backend.retrieval.hybrid_retriever import HybridRetriever

logger = logging.getLogger(__name__)

router = APIRouter()

class RetrieveRequest(BaseModel):
    query: str
    top_k: int = 5

@router.post("/retrieve")
async def retrieve_chunks(request: Request, payload: RetrieveRequest):
    """
    Retrieves the most relevant document chunks for a given query using Hybrid Search.
    """
    try:
        # Access global state instances
        faiss_store = request.app.state.faiss_store
        bm25_store = request.app.state.bm25_store
        embedding_generator = request.app.state.embedding_generator
        
        # Initialize retrievers
        faiss_retriever = FAISSRetriever(faiss_store, embedding_generator)
        bm25_retriever = BM25Retriever(bm25_store)
        hybrid_retriever = HybridRetriever(faiss_retriever, bm25_retriever)
        
        # Execute hybrid search
        results = hybrid_retriever.retrieve(query=payload.query, top_k=payload.top_k)
        
        return {
            "query": payload.query,
            "results": results
        }
    except Exception as e:
        logger.error(f"Retrieval failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Retrieval failed: {str(e)}")
