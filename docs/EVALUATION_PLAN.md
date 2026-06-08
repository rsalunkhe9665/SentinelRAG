# Evaluation Plan

This document defines how the project can be tested and compared.

## What to Evaluate

* retrieval quality
* relevance of top chunks
* quality of final answers
* citation grounding
* routing correctness
* access control behavior
* audit trail completeness

## Suggested Comparisons

* BM25 only
* semantic retrieval only
* hybrid retrieval
* hybrid retrieval with rank fusion

## Test Scenarios

* exact keyword queries
* paraphrased questions
* technical acronym queries
* document lookup requests
* role-restricted access requests
* queries with multiple possible sources

## Metrics to Record

* retrieved result relevance
* user-visible answer usefulness
* citation support quality
* retrieval latency
* routing accuracy

## Notes

* Keep evaluation simple at the beginning.
* Record results consistently.
* Use the same document set for fair comparison.
