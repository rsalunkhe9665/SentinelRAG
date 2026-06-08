import fitz  # PyMuPDF
import logging
import os
from typing import List, Dict, Optional, Union

# Configure basic logging for the ingestion module
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def parse_pdf(file_path: str) -> Optional[List[Dict[str, Union[int, str]]]]:
    """
    Parses a PDF file and extracts text page by page using PyMuPDF.
    
    Args:
        file_path (str): The absolute or relative path to the PDF file.
        
    Returns:
        List[Dict]: A list of dictionaries containing 'page_number' and 'text'.
                    Returns None if the file is invalid, corrupted, or not found.
    """
    if not os.path.exists(file_path):
        logger.error(f"File not found: {file_path}")
        return None

    extracted_pages = []
    
    try:
        # Open the PDF document
        doc = fitz.open(file_path)
        
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text = page.get_text("text").strip()
            
            # Append page data. We keep the page even if text is empty 
            # (e.g. image-only pages) so we can track metadata accurately.
            extracted_pages.append({
                "page_number": page_num + 1,  # 1-indexed for human readability
                "text": text
            })
            
        doc.close()
        return extracted_pages
        
    except fitz.FileDataError as e:
        logger.error(f"Failed to open PDF. File data error or corruption: {e}")
        return None
    except Exception as e:
        logger.error(f"An unexpected error occurred while parsing PDF {file_path}: {e}")
        return None


if __name__ == "__main__":
    # Example usage
    sample_pdf = "example.pdf"
    
    # If you have a sample.pdf in the directory, this will test the extraction
    logger.info(f"Attempting to parse '{sample_pdf}'...")
    result = parse_pdf(sample_pdf)
    
    if result is not None:
        logger.info(f"Successfully extracted {len(result)} pages.")
        for page_data in result[:2]:  # Preview first 2 pages
            print(f"--- Page {page_data['page_number']} ---")
            # Truncate text for preview purposes
            content = page_data['text']
            print(content[:200] + ("..." if len(content) > 200 else ""))
    else:
        logger.warning(f"Could not extract data from '{sample_pdf}'. Please ensure the file exists and is a valid PDF.")
