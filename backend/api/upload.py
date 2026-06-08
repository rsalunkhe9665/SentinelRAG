import os
import uuid
import logging
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends, Request
from sqlalchemy.orm import Session

from backend.database.db import get_db
from backend.database.models import Document, Chunk
from backend.ingestion.pdf_parser import parse_pdf
from backend.ingestion.chunker import process_document_chunks

logger = logging.getLogger(__name__)

router = APIRouter()

DOCUMENTS_DIR = "documents"

@router.post("/upload")
async def upload_document(request: Request, file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Ingests a PDF document: parses, chunks, embeds, and indexes it into FAISS and BM25.
    """
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    doc_id = str(uuid.uuid4())
    file_path = os.path.join(DOCUMENTS_DIR, f"{doc_id}_{file.filename}")
    
    # 1. Save File
    try:
        contents = await file.read()
        with open(file_path, "wb") as f:
            f.write(contents)
    except Exception as e:
        logger.error(f"Failed to save file: {e}")
        raise HTTPException(status_code=500, detail="Failed to save uploaded file.")
        
    # 2. Database (Document) initialization
    db_doc = Document(
        document_id=doc_id,
        document_name=file.filename,
        file_path=file_path,
        status="processing"
    )
    db.add(db_doc)
    db.commit()
    
    try:
        # 3. Parse PDF
        pages_data = parse_pdf(file_path)
        if not pages_data:
            raise ValueError("Failed to extract text from PDF or PDF is empty.")
            
        # 4. Chunk
        chunks_data = process_document_chunks(pages_data)
        if not chunks_data:
            raise ValueError("No chunks generated from the document.")
            
        # 5. Database (Chunks) & Prep for Embeddings
        chunk_texts = []
        metadata_list = []
        db_chunks = []
        
        for c_data in chunks_data:
            chunk_id = str(uuid.uuid4())
            text = c_data["chunk_text"]
            
            chunk_texts.append(text)
            
            # Metadata for FAISS/BM25
            meta = {
                "chunk_id": chunk_id,
                "document_id": doc_id,
                "document_name": file.filename,
                "page_number": c_data["page_number"],
                "chunk_text": text
            }
            metadata_list.append(meta)
            
            # DB model
            db_chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    document_id=doc_id,
                    chunk_text=text,
                    page_number=c_data["page_number"],
                    chunk_order=c_data["chunk_order"],
                    embedding_ref=chunk_id, # using chunk_id as reference
                    bm25_ref=chunk_id
                )
            )
            
        # Insert chunks to MySQL
        db.add_all(db_chunks)
        db.commit()
        
        # Access global state stores
        embedding_generator = request.app.state.embedding_generator
        faiss_store = request.app.state.faiss_store
        bm25_store = request.app.state.bm25_store
        
        # 6. Embeddings
        embeddings = embedding_generator.generate_embeddings(chunk_texts)
        
        # 7. Vector Indexing
        faiss_store.add_embeddings(embeddings, metadata_list)
        logger.error("DEBUG: ABOUT TO SAVE FAISS INDEX")
        faiss_store.save("vector_store/faiss.index", "vector_store/faiss_meta.pkl")
        logger.error("DEBUG: FINISHED SAVING FAISS INDEX")
        
        # 8. Lexical Indexing
        bm25_store.add_chunks(metadata_list)
        logger.error("DEBUG: ABOUT TO SAVE BM25 INDEX")
        bm25_store.save("vector_store/bm25.pkl")
        logger.error("DEBUG: FINISHED SAVING BM25 INDEX")
        
        # 9. Finalize
        db_doc.status = "indexed"
        db.commit()
        
        return {
            "status": "success",
            "document_id": doc_id,
            "document_name": file.filename,
            "chunks_created": len(db_chunks),
            "message": "Document indexed successfully"
        }
        
    except Exception as e:
        db_doc.status = "failed"
        db.commit()
        logger.error(f"Ingestion failed for {file.filename}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")
