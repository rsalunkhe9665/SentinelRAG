# System Architecture Overview

SentinelRAG is organized into modular layers so that retrieval, generation, validation, and security can be developed and tested separately.

## Major Components

### 1. User Interface Layer

* Accepts user queries.
* Accepts document uploads.
* Displays answers, citations, and retrieval results.

### 2. API Layer

* Exposes backend endpoints.
* Handles authentication, query processing, upload handling, and result delivery.

### 3. Ingestion Layer

* Extracts text from uploaded documents.
* Splits text into chunks.
* Stores metadata for each chunk.

### 4. Retrieval Layer

* Runs BM25 retrieval.
* Runs semantic vector retrieval.
* Merges and ranks results.

### 5. Routing Layer

* Determines whether the query should be handled in QnA mode or document retrieval mode.

### 6. Generation Layer

* Produces answers using a local LLM.
* Uses retrieved chunks as context.

### 7. Validation Layer

* Checks whether generated answers are grounded in retrieved sources.
* Produces citation confidence signals.

### 8. Security Layer

* Authenticates users.
* Enforces role-based access control.
* Limits access to documents based on permissions.

### 9. Audit Layer

* Assigns a UUID to each request.
* Stores query history, retrieval history, and access history.

## Core Data Flow

```text
User Query / File Upload
        ↓
API Layer
        ↓
Routing or Ingestion Layer
        ↓
Retrieval Layer
        ↓
Generation / Retrieval Response
        ↓
Validation Layer
        ↓
Final Response + Logs
```

## Retrieval Architecture

The retrieval system uses two complementary methods:

* **BM25** for keyword and exact-term matching.
* **Semantic vector search** for meaning-based matching.

The retrieval outputs are merged using a rank-fusion strategy so that both lexical relevance and semantic relevance influence the final result.

## Dual-Mode Operation

### QnA Mode

Used when the user wants an answer to a question. The system:

* routes the query,
* retrieves relevant chunks,
* sends context to the local LLM,
* returns an answer with citations.

### Document Retrieval Mode

Used when the user wants source documents or matching passages. The system:

* routes the query,
* retrieves relevant documents/chunks,
* returns ranked source results without requiring generation.

## Security Model

* Users authenticate before accessing protected content.
* User roles define what documents can be viewed.
* Audit logs store important request events.

## Design Principles

* Keep modules independent.
* Prefer offline/local components where possible.
* Store enough metadata for traceability.
* Avoid hard-coding retrieval logic in the UI.
* Make it easy to improve algorithms later.
