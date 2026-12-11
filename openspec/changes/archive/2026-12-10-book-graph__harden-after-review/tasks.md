# Tasks

## 1. Catalog
- [x] 1.1 Add `fresh` to `update_catalog`; use it in `scan_library`
- [x] 1.2 Tests: corrupt `catalog.json` -> `bgr catalog` rebuilds; incremental update on a corrupt file still errors and leaves it unchanged

## 2. Local server
- [x] 2.1 HEAD under `/api/` returns 405 with `Allow`; HEAD on static files keeps working
- [x] 2.2 Check how dd-llm gets provider keys; choose explicit hand-off or scoped env (see design.md)
- [x] 2.3 Run `node` and `ollama` with the key variables removed
- [x] 2.4 Tests in `tests/test_serve.py`: HEAD generate makes no call; `node` env has no keys after a key is set; settings never echo a key

## 3. Pipeline
- [x] 3.1 `spawn`: placeholder before `Popen`, pid patched after
- [x] 3.2 Split `reap_dead` out of `readiness`; call it from `dispatch`
- [x] 3.3 Tests in `tests/test_pipeline.py`: status leaves a dead RUNNING manifest byte-identical; `next` converts it; a fast child's manifest survives

## 4. Docs
- [x] 4.1 `CLAUDE.md`: `ingest.py` wraps `dd_extract`; add `tables.py` and `html2pdf.mjs`
- [x] 4.2 `docs/DEV/review-by-opus-5-5.md`: note at the top that B1-B12 are fixed (CHANGELOG)
- [x] 4.3 CHANGELOG entry naming `book-graph__harden-after-review`

## 5. Verify
- [x] 5.1 `pip install -e ".[dev,ingest]"` then `pytest` passes
