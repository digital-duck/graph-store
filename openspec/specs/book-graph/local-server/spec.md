# book-graph/local-server Specification

## Purpose

What `bookgraph serve` accepts and how it treats secrets. The server runs on 127.0.0.1 and spends model calls, so only same-origin GET requests may start work, read-only methods never do, and the API keys typed on the Settings page stay in memory and out of child processes.

## Requirements

### Requirement: Read-only methods never spend model calls
`bookgraph serve` SHALL start generation or PDF export only for a same-origin GET under `/api/`. HEAD, and any other method
except the settings PUT, under `/api/` SHALL return 405 and do no work.

#### Scenario: HEAD on generate
- **WHEN** a client sends `HEAD /api/generate?...` with a valid Host
- **THEN** the response is 405 and no model call is made

#### Scenario: HEAD on a static file
- **WHEN** a client sends `HEAD` for a built site file
- **THEN** the response has the headers of the GET and no body

### Requirement: API keys stay out of child processes
Keys set on the Settings page SHALL be kept in memory (the server's own environment, which the model adapters read). Child
processes that do not need them (`node` and `npm` for PDF export, `ollama list`) SHALL run with the provider key variables
removed from their environment, and keys SHALL never be returned by the API or written to disk.

#### Scenario: PDF export after a key is set
- **WHEN** a key is set via `PUT /api/settings` and `/api/pdf` then runs `node`
- **THEN** the `node` process environment contains none of the provider key variables set by the Settings page

#### Scenario: Settings read back
- **WHEN** `GET /api/settings` runs after a key was set
- **THEN** the response contains `<name>_set: true` and no key value
