import logging
from typing import List, Dict, Union

# Configure basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """
    Splits a single string into smaller overlapping chunks based on word count.
    
    Args:
        text (str): The text to be chunked.
        chunk_size (int): The maximum number of words per chunk.
        overlap (int): The number of words to overlap between consecutive chunks.
        
    Returns:
        List[str]: A list of text chunks.
    """
    words = text.split()
    chunks = []
    
    if not words:
        return chunks
        
    i = 0
    while i < len(words):
        chunk_words = words[i:i + chunk_size]
        chunks.append(" ".join(chunk_words))
        i += chunk_size - overlap
        
    return chunks

def process_document_chunks(
    pages_data: List[Dict[str, Union[int, str]]], 
    chunk_size: int = 250, 
    overlap: int = 25
) -> List[Dict[str, Union[int, str]]]:
    """
    Processes extracted pages and returns a list of chunks with preserved metadata.
    
    Args:
        pages_data (List[Dict]): Output from the pdf_parser (list of page dicts).
        chunk_size (int): Max words per chunk.
        overlap (int): Overlap in words.
        
    Returns:
        List[Dict]: A list of chunks with their corresponding page number and chunk order.
    """
    if not pages_data:
        logger.warning("No page data provided for chunking.")
        return []

    final_chunks = []
    chunk_order = 1
    
    for page in pages_data:
        page_num = page.get("page_number")
        text = page.get("text", "")
        
        # Skip empty pages
        if not text.strip():
            continue
            
        page_chunks = chunk_text(text, chunk_size=chunk_size, overlap=overlap)
        
        for c_text in page_chunks:
            final_chunks.append({
                "chunk_text": c_text,
                "page_number": page_num,
                "chunk_order": chunk_order
            })
            chunk_order += 1
            
    logger.info(f"Generated {len(final_chunks)} chunks from {len(pages_data)} pages.")
    return final_chunks

if __name__ == "__main__":
    # Example usage
    
    # Mock data simulating output from pdf_parser.py
    mock_pages = [
        {
            "page_number": 1, 
            "text": "SentinelRAG is a secure offline hybrid RAG framework. It is designed to work in isolated environments. " * 5
        },
        {
            "page_number": 2, 
            "text": "It supports BM25 and semantic retrieval. Both methods are fused using rank fusion. " * 5
        }
    ]
    
    logger.info("Testing chunker logic...")
    # Using small chunk sizes just to demonstrate the split and overlap
    chunks = process_document_chunks(mock_pages, chunk_size=15, overlap=5)
    
    for chunk in chunks[:4]:
        print(f"--- Chunk {chunk['chunk_order']} (Page: {chunk['page_number']}) ---")
        print(f"Text: {chunk['chunk_text']}\n")
