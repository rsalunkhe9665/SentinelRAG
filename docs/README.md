# SentinelRAG

SentinelRAG is a secure, offline-capable, multi-domain Retrieval-Augmented Generation (RAG) framework designed to support two operating modes:

1. **QnA Mode** – answer user questions using retrieved document evidence.
2. **Document Retrieval Mode** – locate and return relevant source documents or chunks.

The system combines lexical retrieval and semantic retrieval to improve accuracy and robustness across mixed document collections.

## Core Goals

* Retrieve relevant information from large document sets.
* Support both answer generation and document retrieval.
* Keep the system deployable in an offline or on-premise environment.
* Validate answers with source evidence.
* Track requests for traceability and audit.
* Restrict access using role-based permissions.

## Main Features

* PDF/document upload
* Text extraction and chunking
* BM25 lexical search
* Semantic vector search
* Hybrid retrieval using rank fusion
* Query routing for dual-mode operation
* Citation validation
* User authentication and RBAC
* Request tracing with UUIDs
* Retrieval logs and audit history

## High-Level Workflow

1. User uploads documents.
2. Text is extracted and split into chunks.
3. Chunks are indexed in both BM25 and vector storage.
4. User submits a query.
5. Query router decides whether to use QnA mode or document retrieval mode.
6. Hybrid retrieval fetches candidate chunks.
7. Results are ranked and validated.
8. The final output is returned with source references.

## Suggested Project Structure

```text
SentinelRAG/
├── docs/
├── backend/
├── frontend/
├── documents/
├── vector_store/
├── bm25_store/
├── logs/
└── README.md
```

## Technology Stack

* **Frontend:** React
* **Backend:** FastAPI
* **Vector Store:** FAISS
* **Lexical Retrieval:** BM25
* **Embedding Model:** BGE small English embedding model
* **LLM Runtime:** Ollama with a local model such as Llama 3
* **Auth:** JWT-based login with RBAC
* **Document Parsing:** PyMuPDF

## Development Approach

The project should be implemented in phases:

* Build ingestion and indexing first.
* Then implement hybrid retrieval.
* Then add routing and generation.
* Then add security and audit features.
* Finally improve citation validation and evaluation.

## Notes

* The system is designed as a research and prototype framework.
* Exact models and deployment details can be updated during implementation.
* Keep the architecture modular so that retrieval, generation, validation, and security can evolve independently.
