from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from backend.database.db import get_db, engine, Base
from backend.database import models
import pymysql

from backend.ingestion.embedding_generator import EmbeddingGenerator
from backend.retrieval.faiss_store import FAISSStore
from backend.retrieval.bm25_store import BM25Store
from backend.api import upload, retrieve

# Attempt to create the database if it doesn't exist
try:
    conn = pymysql.connect(host='localhost', user='root', password='Rahul@9665')
    conn.cursor().execute('CREATE DATABASE IF NOT EXISTS sentinelrag')
    conn.close()
except Exception as e:
    print(f"Note: Could not automatically verify/create database: {e}")

# Create tables
try:
    models.Base.metadata.create_all(bind=engine)
except Exception as e:
    print(f"Note: Could not create tables: {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load global machine learning and indexing state
    app.state.embedding_generator = EmbeddingGenerator()
    app.state.faiss_store = FAISSStore()
    app.state.bm25_store = BM25Store()
    
    # Optionally load indices if they exist
    app.state.faiss_store.load("vector_store/faiss.index", "vector_store/faiss_meta.pkl")
    app.state.bm25_store.load("vector_store/bm25.pkl")
    
    yield
    
    # Persist state on shutdown
    app.state.faiss_store.save("vector_store/faiss.index", "vector_store/faiss_meta.pkl")
    app.state.bm25_store.save("vector_store/bm25.pkl")

app = FastAPI(title="SentinelRAG API", description="Secure, offline-capable hybrid RAG framework", lifespan=lifespan)

# Register routers
app.include_router(upload.router)
app.include_router(retrieve.router)

@app.get("/")
def read_root(db: Session = Depends(get_db)):
    try:
        # Test DB connection
        db.execute(text("SELECT 1"))
        db_status = "Connected to MySQL successfully"
    except Exception as e:
        db_status = f"Database connection error: {str(e)}"
        
    return {
        "message": "Welcome to SentinelRAG API",
        "database_status": db_status
    }
