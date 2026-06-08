# API Design

This document lists the planned backend endpoints.

## Core Endpoints

### `POST /upload`

Uploads one or more documents.

**Purpose:**

* accept documents
* extract text
* prepare chunks
* start indexing

### `POST /query`

Accepts a query and returns a response.

**Purpose:**

* route the query
* run retrieval
* optionally generate an answer
* return citations or source results

### `GET /documents`

Lists uploaded documents accessible to the current user.

### `GET /documents/{id}`

Returns metadata or details for one document.

### `POST /login`

Authenticates a user and returns a token.

### `POST /logout`

Invalidates the current session or token handling flow.

### `GET /audit/{request_id}`

Returns audit data for a request UUID.

### `GET /citations/{request_id}`

Returns citation information linked to a response.

## Endpoint Design Notes

* Keep request and response schemas explicit.
* Return structured JSON.
* Include request IDs in important responses.
* Keep retrieval and generation output easy to inspect.

## Suggested Response Fields

For query responses, include:

* request_id
* mode used
* top sources
* final answer or document matches
* citation details
* confidence indicator if available

## Error Handling

The API should return clear errors for:

* invalid file format
* empty documents
* authentication failure
* permission denied
* retrieval failure
* model failure
