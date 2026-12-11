# Proposal

## Why

A review of book-graph after the Opus 5.5 fixes (B1-B12) found defects in the newer code (catalog, serve, pipeline) and
documentation that no longer matches the code:

- `bookgraph catalog` is the documented way to rebuild a damaged `catalog.json`, but it reads the damaged file first and fails
  with the same error, so the only recovery is deleting the file by hand.
- `bookgraph serve` answers `HEAD /api/generate` by running a full (paid) generation.
- API keys entered on the Settings page are written to `os.environ`, so every later child process (`node`, `ollama`) inherits them.
- `pipeline.spawn` writes its RUNNING placeholder after starting the child, so it can overwrite the child's own manifest, and
  `readiness()` (used by `bgr status`) rewrites manifests as a side effect of a read.
- `CLAUDE.md` still calls `ingest.py` a verbatim PyMuPDF ingester (it wraps `dd_extract`) and omits `tables.py`; the Opus review
  doc does not say B1-B12 are fixed.

## What Changes

- `scan_library` rebuilds `catalog.json` without reading the old file; `update_catalog` still refuses a damaged one.
- `serve` handles HEAD for static files only; HEAD (and any non-GET method) under `/api/` returns 405 and starts nothing.
- Settings keys are held in memory and passed to the code that needs them; `node` and `ollama` child processes run with the
  keys removed from their environment.
- `spawn` writes the placeholder manifest before `Popen`, then records the pid; a read-only readiness query no longer writes,
  and the "process gone" repair moves to an explicit step run by `bgr next`/`dispatch`.
- Docs: fix the `CLAUDE.md` architecture notes; mark B1-B12 fixed in the review doc.

Out of scope (separate changes): tightening `write_root_ok` to the book/library root, per-step subprocess cost, CI and
linting, and a real-model `extract` run.

## Capabilities

### New Capabilities
- `book-graph/library-catalog`: the library's `catalog.json`, its locking, and rebuilding it from the books on disk.
- `book-graph/local-server`: what `bookgraph serve` accepts, and what it does with API keys.
- `book-graph/pipeline-manifests`: how step manifests are written and when a status query may change them.

### Modified Capabilities
None.

## Impact

`src/bookgraph/catalog.py`, `serve.py`, `pipeline.py`, `CLAUDE.md`, `docs/DEV/review-by-opus-5-5.md`, and tests in
`tests/test_core.py`, `tests/test_serve.py`, `tests/test_pipeline.py`. No dependency or recipe change.
