import logging
import numpy as np
from typing import List
from sentence_transformers import SentenceTransformer

# Configure basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Default model as specified in TECH_STACK.md
DEFAULT_MODEL_NAME = "BAAI/bge-small-en-v1.5"

class EmbeddingGenerator:
    """
    A class to generate dense vector embeddings for text chunks using SentenceTransformers.
    """
    def __init__(self, model_name: str = DEFAULT_MODEL_NAME):
        """
        Initializes the embedding generator with the specified SentenceTransformer model.
        
        Args:
            model_name (str): HuggingFace model ID or local path.
        """
        logger.info(f"Loading embedding model: {model_name}...")
        try:
            self.model = SentenceTransformer(model_name)
            logger.info("Embedding model loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load model {model_name}: {e}")
            raise

    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        """
        Generates normalized embeddings for a list of text strings.
        
        Args:
            texts (List[str]): The list of text chunks to embed.
            
        Returns:
            np.ndarray: A 2D numpy array of embeddings, shape (len(texts), embedding_dim).
                        Normalized embeddings are suitable for FAISS Inner Product search.
        """
        if not texts:
            logger.warning("Empty text list provided for embedding generation.")
            return np.array([])
            
        logger.info(f"Generating embeddings for {len(texts)} chunks...")
        # BGE models generally recommend normalizing embeddings for retrieval.
        embeddings = self.model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
        return embeddings

if __name__ == "__main__":
    # Example usage
    
    # Initialize the generator
    generator = EmbeddingGenerator()
    
    # Mock data from chunker.py
    sample_texts = [
        "SentinelRAG is a secure offline hybrid RAG framework.",
        "It supports BM25 and semantic retrieval."
    ]
    
    logger.info("Testing embedding generation...")
    embeddings = generator.generate_embeddings(sample_texts)
    
    print(f"Generated embeddings shape: {embeddings.shape}")
    print(f"Embedding type: {type(embeddings)}")
    print(f"Sample vector (first 5 dimensions of chunk 1): {embeddings[0][:5]}")
