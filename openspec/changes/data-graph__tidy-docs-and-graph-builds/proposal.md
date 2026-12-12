# Proposal

## Why

The code review of 2026-12-10 left a short list of small items that change no behavior and need no spec, and that earlier
changes (`data-graph__harden-model-checks`, `data-graph__tighten-draft-write`) deliberately did not cover:
- **Setup is undocumented.** Under the default `python` the tests fail at collection (`ModuleNotFoundError: datagraf`, then
  `zinet`); they pass in the `graf` conda environment, and only `pip install -e ".[dev]"` is written down. The earlier review
  (2026-11-25) flagged this and it is still open.
- **No user guide.** `docs/GUIDE/` does not exist; the commands are described only in the README's short "Use" section and in
  `docs/DEV/plan.md`, which is a design record and not a guide. The problem codes `dgr validate` prints (including the new
  `METRIC_CYCLE` and `AMBIGUOUS_SOURCE`) are explained nowhere a user would look.
- **The lineage graph is built up to four times per `ask`.** `pick_datasets` calls `L.build(model)` inside a loop over metrics
  and again for the join graph; `context()` builds it again. The graph depends only on the model, so one build is enough.
- **A private helper is imported across modules.** `steps.draft_plan` calls `D._yes`, left over from
  `data-graph__tighten-draft-write`.
- **The review document's status is stale.** `docs/DEV/review-by-opus-5-5.md` still lists the implicit-join warning, the
  ambiguous source and the cycle gap as open, though three changes since closed them.

## What Changes

- README: say which environment the package and its tests run in (`graf`), and how to run the tests from it.
- New `docs/GUIDE/README.md`: install, a walk through each `dgr` command on the bundled examples, how to read exit codes and
  problem codes, and how to run `ask` and `draft --enrich`.
- `ask.pick_datasets` and `ask.context` build the lineage graph once and share it; results unchanged.
- `draft._yes` becomes a public helper used by `draft.write` and `steps.draft_plan`.
- `docs/DEV/review-by-opus-5-5.md` gets a status section pointing at the closing changes, and the items still open are named.
- No change to any command, output, exit code, recipe or model file. Nothing in this change alters behavior a spec describes.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The change sets `skip_specs: true`: it is documentation and an internal refactor.

## Impact

- Code: `src/datagraf/ask.py`, `src/datagraf/draft.py`, `src/datagraf/steps.py`.
- Docs: `README.md`, new `docs/GUIDE/README.md`, `docs/DEV/review-by-opus-5-5.md`, `docs/DEV/plan.md` (a pointer to the guide).
- Tests: a test that `context()` builds the graph once; the existing suite (120) is the safety net for the refactor.
- Not in this change, on purpose:
  - `table_of`'s last-dotted-part fallback at query time. `dgr validate` now warns about the case (`AMBIGUOUS_SOURCE`); what
    `ask` should do about it is a behavior decision, not tidying.
  - `words()`'s plural stemming ("class" becomes "clas"). Both sides of a match are stemmed alike, and changing it would make
    "class" and "classes" stop matching.
  - Model-scoped metrics in `profile` and `draft.check`, and the sampling note for `profile` past 1M rows.
  - `CLAUDE.md`, which holds uncommitted work of its own.
