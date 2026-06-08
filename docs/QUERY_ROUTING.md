# Query Routing

Query routing decides which flow should handle a user request.

## Supported Modes

### QnA Mode

Used when the user asks a question and expects an answer.

### Document Retrieval Mode

Used when the user wants relevant documents or passages.

## Routing Inputs

The router may inspect:

* query wording
* query intent
* keywords such as question words or retrieval terms
* user-selected mode if available

## Routing Output

The router should return:

* selected mode
* routing confidence or decision reason if available
* downstream processing path

## Example Routing Rules

* Queries asking for explanation, meaning, or answer → QnA Mode.
* Queries asking to find, show, list, or locate documents → Document Retrieval Mode.

## Design Notes

* Start with simple routing logic.
* Keep the router independent of retrieval implementation.
* Make routing easy to extend later.
