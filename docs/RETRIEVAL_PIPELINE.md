# Retrieval Pipeline

This document defines the document ingestion and retrieval workflow.

## Ingestion Flow

```text
Document Upload
    ↓
Text Extraction
    ↓
Chunking
    ↓
Metadata Assignment
    ↓
Embedding Generation
    ↓
FAISS Indexing
    ↓
BM25 Indexing
```

## Chunking Requirements

Each chunk should preserve enough context to remain meaningful.

Chunk metadata should include:

* document name
* document ID
* chunk ID
* page number if available
* source location
* upload timestamp

## Lexical Retrieval

BM25 is used to find chunks that contain matching terms, abbreviations, and domain-specific keywords.

## Semantic Retrieval

Vector search is used to find chunks that are semantically similar to the query, even when the wording differs.

## Hybrid Retrieval Flow

```text
Query
  ↓
BM25 Retrieval
  ↓
Semantic Retrieval
  ↓
Merge Candidate Chunks
  ↓
Rank Fusion
  ↓
Top Results
```

## Rank Fusion

Rank fusion combines the two retrieval lists into one final list.

The objective is to avoid depending only on exact keyword matching or only on semantic similarity.

## Output of Retrieval Layer

The retrieval layer should return:

* chunk text
* source document name
* chunk metadata
* retrieval score or rank

## Design Notes

* Retrieval should remain reproducible.
* Store enough information to explain why a chunk was returned.
* Retrieval and generation should remain separate modules.
