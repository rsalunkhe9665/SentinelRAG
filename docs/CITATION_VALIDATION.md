# Citation Validation

Citation validation ensures that responses stay grounded in retrieved evidence.

## Why It Is Needed

RAG systems can still produce answers that sound correct but are weakly supported. Citation validation helps reduce that risk.

## Validation Inputs

* generated answer text
* retrieved source chunks
* source metadata
* similarity signals

## Validation Concept

Compare the answer against retrieved evidence and estimate whether the answer is adequately supported.

## Possible Outputs

* supported
* partially supported
* weakly supported
* unsupported

## What to Store

* source chunk IDs
* citation text
* validation score
* request ID
* timestamp

## Design Notes

* Validation should be explainable.
* Validation should not replace retrieval.
* Validation should help the user trust the response.
* Validation results should be visible in logs or metadata.
