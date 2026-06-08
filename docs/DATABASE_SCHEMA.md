# Database Purpose

The database stores metadata, authentication records, access records, and audit logs.

## Suggested Entities

### Users

Stores login-related information and basic identity data.

Possible fields:

* user_id
* username
* password_hash
* role
* created_at
* status

### Roles

Stores role definitions used by access control.

Possible fields:

* role_id
* role_name
* description

### Documents

Stores metadata for uploaded documents.

Possible fields:

* document_id
* document_name
* file_path
* owner_id
* uploaded_at
* access_scope
* status

### Chunks

Stores chunk metadata for retrieval.

Possible fields:

* chunk_id
* document_id
* chunk_text
* page_number
* chunk_order
* embedding_ref
* bm25_ref

### Queries

Stores user queries and routing details.

Possible fields:

* request_id
* user_id
* query_text
* mode_used
* created_at

### Retrieval Logs

Stores retrieval results and ranking details.

Possible fields:

* retrieval_id
* request_id
* chunk_id
* rank
* score
* source_method

### Citations

Stores evidence links for generated answers.

Possible fields:

* citation_id
* request_id
* chunk_id
* confidence_score
* citation_text

### Audit Logs

Stores traceable activity events.

Possible fields:

* audit_id
* request_id
* user_id
* action_type
* timestamp
* details

## Relationships

* One user can upload many documents.
* One document can have many chunks.
* One query can produce many retrieval results.
* One response can contain multiple citations.
* One request can have multiple audit records.

## Notes

* Keep metadata normalized enough for clarity.
* Do not store unnecessary sensitive content.
* Use UUIDs where traceability is important.
