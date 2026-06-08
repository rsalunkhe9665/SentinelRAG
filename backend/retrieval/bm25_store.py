import logging
import pickle
import os
from typing import List, Dict, Any, Tuple
from rank_bm25 import BM25Okapi

# Configure basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BM25Store:
    """
    A lexical search store utilizing BM25 (Okapi) for exact keyword and term matching.
    """
    def __init__(self):
        self.bm25 = None
        # Stores metadata corresponding to the indexed documents
        self.corpus_data = []

    def _tokenize(self, text: str) -> List[str]:
        """
        Simple tokenizer. Lowercases and splits by whitespace.
        For production, you may want to use a more robust NLP tokenizer (like NLTK or SpaCy).
        """
        return text.lower().split()

    def add_chunks(self, chunks: List[Dict[str, Any]]):
        """
        Adds chunks to the BM25 index and rebuilds the BM25 model.
        
        Args:
            chunks (List[Dict]): List of dictionaries containing at least a 'chunk_text' field.
        """
        if not chunks:
            logger.warning("No chunks provided to BM25 store.")
            return
            
        self.corpus_data.extend(chunks)
        
        # BM25 in python is typically built in-memory over the full corpus
        tokenized_corpus = [self._tokenize(doc.get('chunk_text', '')) for doc in self.corpus_data]
        self.bm25 = BM25Okapi(tokenized_corpus)
        logger.info(f"BM25 index built/updated with {len(self.corpus_data)} total chunks.")

    def search(self, query: str, top_k: int = 5) -> List[Tuple[Dict[str, Any], float]]:
        """
        Searches the BM25 index and returns top_k results with scores.
        
        Args:
            query (str): The search query text.
            top_k (int): Number of top results to return.
            
        Returns:
            List[Tuple[Dict, float]]: A list of (metadata, score) tuples.
        """
        if self.bm25 is None or not self.corpus_data:
            logger.warning("BM25 index is empty. Please add chunks first.")
            return []
            
        tokenized_query = self._tokenize(query)
        scores = self.bm25.get_scores(tokenized_query)
        
        # Get indices of the top k highest scores
        top_n_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]
        
        results = []
        for idx in top_n_indices:
            if scores[idx] > 0:  # Only return matches with a score > 0
                results.append((self.corpus_data[idx], float(scores[idx])))
                
        return results

    def save(self, filepath: str):
        """Saves the BM25 model and corpus data to disk using pickle."""
        with open(filepath, 'wb') as f:
            pickle.dump({'bm25': self.bm25, 'corpus': self.corpus_data}, f)
        logger.info(f"BM25 store saved to {filepath}")

    def load(self, filepath: str):
        """Loads the BM25 model and corpus data from disk."""
        if not os.path.exists(filepath):
            logger.error(f"File not found: {filepath}")
            return
            
        with open(filepath, 'rb') as f:
            data = pickle.load(f)
            self.bm25 = data.get('bm25')
            self.corpus_data = data.get('corpus', [])
        logger.info(f"BM25 store loaded from {filepath} ({len(self.corpus_data)} chunks).")
