# SentinelRAG Roadmap

This roadmap divides development into practical steps.

### Phase 1: Foundation

* Create folder structure.
* Set up backend environment.
* Prepare document ingestion pipeline.
* Define metadata schema.
* Create initial markdown documentation.

### Phase 2: Ingestion and Indexing

* Upload documents.
* Extract text.
* Chunk content.
* Generate embeddings.
* Build BM25 index.
* Build vector index.

### Phase 3: Hybrid Retrieval

* Implement query input.
* Run BM25 retrieval.
* Run semantic retrieval.
* Merge results.
* Return top relevant chunks.

### Phase 4: Generation and Routing

* Add local LLM integration.
* Add QnA mode.
* Add document retrieval mode.
* Route queries based on intent.

### Phase 5: Validation and Traceability

* Add citation validation.
* Add confidence scoring.
* Add UUID-based request logging.
* Store retrieval history.

### Phase 6: Security

* Add login.
* Add JWT authentication.
* Add role-based access control.
* Restrict corpora by role.

### Phase 7: Optimization

* Improve chunking strategy.
* Tune retrieval thresholds.
* Improve ranking quality.
* Add reranking only if required.

### Phase 8: Evaluation

* Test retrieval quality.
* Compare BM25 only vs semantic only vs hybrid.
* Measure citation grounding.
* Measure response quality.

## Milestone Order

1. Document upload works.
2. Text is extracted successfully.
3. Chunks are created correctly.
4. Retrieval returns relevant chunks.
5. LLM produces grounded answers.
6. Security and logs work.
