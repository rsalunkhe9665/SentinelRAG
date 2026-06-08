# Security Architecture

SentinelRAG is intended to support secure access to document collections.

## Security Goals

* Authenticate users before access.
* Restrict documents by role.
* Keep the system suitable for offline or on-premise use.
* Maintain traceability of retrieval and answer generation.

## Authentication

Use a token-based authentication flow with JWT.

## Authorization

Use role-based access control to decide:

* which users can view which documents,
* which users can query protected corpora,
* which users can access logs or audit data.

## Document Access Control

Documents should carry an access scope or visibility level so retrieval respects permissions.

## Logging and Traceability

Store:

* request UUID
* user identity
* access event
* retrieved source IDs
* response generation event

## Offline Deployment Note

The system should be designed so that it can operate without depending on public cloud inference for the main retrieval and generation path.

## Security Design Principles

* Never expose raw secrets in code.
* Keep tokens short-lived where possible.
* Validate permissions before retrieval.
* Log access decisions.
* Separate public and protected corpora.
