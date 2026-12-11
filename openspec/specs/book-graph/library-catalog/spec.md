# book-graph/library-catalog Specification

## Purpose

The library's `catalog.json`: one file listing every press, book and chapter with what has been generated. It is written under a lock and replaced atomically so concurrent runs do not lose updates, and it can always be rebuilt from the books on disk, even when the file is damaged.

## Requirements

### Requirement: Rebuilding a damaged catalog
`bookgraph catalog` SHALL rebuild `<library>/catalog.json` from every `<press>/<book>/book.yaml` under the library, even when the
existing `catalog.json` is missing or is not valid JSON.

#### Scenario: Catalog file is corrupt
- **WHEN** `catalog.json` contains invalid JSON and `bookgraph catalog` runs
- **THEN** the file is replaced by a valid catalog listing every book found, and the command exits 0

#### Scenario: Incremental update meets a corrupt file
- **WHEN** a generation run registers a book and `catalog.json` is invalid JSON
- **THEN** the update fails with an error that names `bookgraph catalog`, and the damaged file is left unchanged

### Requirement: Rebuild is serialized with other writers
The rebuild SHALL hold the same lock and replace the file atomically as every other catalog write.

#### Scenario: Concurrent registration
- **WHEN** a rebuild and a book registration run at the same time
- **THEN** the final file is valid JSON and lists every book
