import logging
import faiss
import numpy as np
import os
import pickle
from typing import List, Tuple, Dict, Any

# Configure basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class FAISSStore:
    """
    A vector store utilizing FAISS for fast similarity search of dense embeddings.
    """
    def __init__(self, embedding_dim: int = 384):
        """
        Initializes FAISS store. 
        384 is the default dimension for BAAI/bge-small-en-v1.5.
        """
        self.embedding_dim = embedding_dim
        # Using Inner Product since embeddings are normalized (Equivalent to Cosine Similarity)
        self.index = faiss.IndexFlatIP(embedding_dim)
        # Store metadata corresponding to the vectors by index
        self.metadata_store = []

    def add_embeddings(self, embeddings: np.ndarray, metadata: List[Dict[str, Any]]):
        """
        Adds embeddings and their corresponding metadata to the index.
        
        Args:
            embeddings (np.ndarray): 2D numpy array of embeddings.
            metadata (List[Dict]): List of metadata dictionaries (e.g. chunk_id, text).
        """
        if embeddings.shape[0] != len(metadata):
            raise ValueError("Number of embeddings must match number of metadata items.")
            
        if embeddings.shape[1] != self.embedding_dim:
            raise ValueError(f"Expected embedding dimension {self.embedding_dim}, got {embeddings.shape[1]}")
            
        # FAISS requires float32
        embeddings = embeddings.astype(np.float32)
        
        self.index.add(embeddings)
        self.metadata_store.extend(metadata)
        logger.info(f"Added {embeddings.shape[0]} embeddings. Total vectors in FAISS: {self.index.ntotal}")

    def search(self, query_embedding: np.ndarray, top_k: int = 5) -> List[Tuple[Dict[str, Any], float]]:
        """
        Searches the FAISS index for the closest matches.
        
        Args:
            query_embedding (np.ndarray): The embedded query.
            top_k (int): Number of top results to return.
            
        Returns:
            List[Tuple[Dict, float]]: List of tuples containing (metadata, score).
        """
        if self.index.ntotal == 0:
            logger.warning("FAISS index is empty. Please add embeddings first.")
            return []
            
        query_embedding = query_embedding.astype(np.float32)
        if len(query_embedding.shape) == 1:
            query_embedding = np.expand_dims(query_embedding, axis=0)
            
        # Ensure we don't ask for more results than we have
        k = min(top_k, self.index.ntotal)
        
        scores, indices = self.index.search(query_embedding, k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1:  # FAISS returns -1 if it can't find enough vectors
                results.append((self.metadata_store[idx], float(scores[0][i])))
                
        return results

    def save(self, index_path: str, meta_path: str):
        """Saves the FAISS index and metadata to disk."""
        logger.error(f"DEBUG: INSIDE FAISS_STORE SAVE. PATH: {index_path}")
        try:
            abs_index_path = os.path.abspath(index_path)
            abs_meta_path = os.path.abspath(meta_path)
            logger.error(f"DEBUG: ABSOLUTE PATHS: {abs_index_path}, {abs_meta_path}")
            
            faiss.write_index(self.index, abs_index_path)
            logger.error("DEBUG: FAISS WRITE SUCCESS")
            
            with open(abs_meta_path, 'wb') as f:
                pickle.dump(self.metadata_store, f)
            logger.error("DEBUG: METADATA PICKLE SUCCESS")
            
            logger.info(f"FAISS index saved to {abs_index_path} and metadata to {abs_meta_path}")
        except Exception as e:
            logger.error(f"DEBUG: FAISS SAVE FAILED WITH EXCEPTION: {e}")

    def load(self, index_path: str, meta_path: str):
        """Loads the FAISS index and metadata from disk."""
        if not os.path.exists(index_path) or not os.path.exists(meta_path):
            logger.error("Index or metadata file not found.")
            return
            
        self.index = faiss.read_index(index_path)
        with open(meta_path, 'rb') as f:
            self.metadata_store = pickle.load(f)
            
        self.embedding_dim = self.index.d
        logger.info(f"Loaded FAISS index with {self.index.ntotal} vectors.")
