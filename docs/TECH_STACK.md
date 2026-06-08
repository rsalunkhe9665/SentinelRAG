# Selected Technologies

### Frontend

* React

### Backend

* FastAPI

### Retrieval

* BM25 for lexical search
* Semantic embeddings for vector search
* FAISS for vector indexing
* Rank fusion for combining retrieval results

### Parsing and Processing

* PyMuPDF for PDF/text extraction
* Text chunking utility of choice during implementation

### LLM Runtime

* Ollama for local model execution
* Local model such as Llama 3

### Security

* JWT authentication
* Role-based access control

### Storage

* A database for metadata, logs, and user-related records
* Local storage for uploaded documents and retrieval artifacts

## Why These Choices Fit the Project

* FastAPI is suitable for modular API design.
* React is suitable for a responsive frontend.
* FAISS supports fast offline similarity search.
* BM25 supports exact lexical matching.
* Local LLM use supports offline and secure deployment.
* JWT and RBAC support controlled access.

## Algorithm Choices

### Retrieval Algorithms

* BM25
* Semantic vector similarity
* Rank fusion for hybrid retrieval

### Planned Validation Concepts

* Source-chunk similarity checks
* Citation grounding checks
* Confidence scoring based on evidence alignment

## Notes

* Keep the stack stable once implementation begins.
* Update documentation if any component changes.
* Do not introduce unnecessary tools before the core pipeline works.
