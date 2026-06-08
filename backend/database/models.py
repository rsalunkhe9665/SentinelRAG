from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.sql import func
from .db import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(String(36), primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(50), default="user")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String(20), default="active")

class Document(Base):
    __tablename__ = "documents"

    document_id = Column(String(36), primary_key=True, index=True)
    document_name = Column(String(255), nullable=False)
    file_path = Column(String(512), nullable=False)
    owner_id = Column(String(36), ForeignKey("users.user_id"))
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    access_scope = Column(String(50), default="private")
    status = Column(String(50), default="processing")

class Chunk(Base):
    __tablename__ = "chunks"

    chunk_id = Column(String(36), primary_key=True, index=True)
    document_id = Column(String(36), ForeignKey("documents.document_id"))
    chunk_text = Column(Text, nullable=False)
    page_number = Column(Integer, nullable=True)
    chunk_order = Column(Integer, nullable=False)
    embedding_ref = Column(String(255)) # Reference ID for FAISS
    bm25_ref = Column(String(255)) # Reference ID for BM25

class Citation(Base):
    __tablename__ = "citations"

    citation_id = Column(String(36), primary_key=True, index=True)
    request_id = Column(String(36), index=True)
    chunk_id = Column(String(36), ForeignKey("chunks.chunk_id"))
    confidence_score = Column(Integer)
    citation_text = Column(Text)

class AuditLog(Base):
    __tablename__ = "audit_logs"

    audit_id = Column(String(36), primary_key=True, index=True)
    request_id = Column(String(36), index=True)
    user_id = Column(String(36), ForeignKey("users.user_id"))
    action_type = Column(String(100), nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    details = Column(Text)
