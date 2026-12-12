# Tasks

Run tests from the data-graph repo with the `graf` environment's Python (`/home/gongai/anaconda3/envs/graf/bin/python -m pytest`). Baseline: 120 pass. No task changes a command's output.

## 1. Build the lineage graph once (`ask.py`)

- [x] 1.1 Add a test in `tests/test_recipes.py` that counts calls to `lineage.build` (monkeypatch) during `A.context(model, question)` for a question that names a model-scoped metric and a dataset, and asserts exactly one; verify it fails first (it builds more than once today).
- [x] 1.2 Let `pick_datasets` take an optional prebuilt graph, build it once at most, and have `context()` build one graph and pass it on; verify the 1.1 test passes and the `TestContext` tests and every `uses` / dataset-list assertion in the suite still pass unchanged.

## 2. A public helper for the overwrite flag

- [x] 2.1 Rename `draft._yes` to `draft.is_yes` and use it in `draft.write` and `steps.draft_plan`; verify `grep -rn "_yes" src` finds nothing outside the definition's old name, and the `ossie_draft` recipe tests (including the overwrite ones) pass.

## 3. Setup note and user guide

- [x] 3.1 Update the README's Install section: say that the package and its test dependencies live in the `graf` conda environment (`conda activate graf`, or call `/home/gongai/anaconda3/envs/graf/bin/python -m pytest` directly), and that under another Python the tests fail at collection until `pip install -e ".[dev]"` has run there; verify by running the documented `pytest` command and seeing the suite pass.
- [x] 3.2 Write `docs/GUIDE/README.md`: install and environment; one short section per command (`validate`, `check`, `show`, `lineage`, `impact`, `export`, `render`, `profile`, `draft`, `ask`, `bench`) with an example on `tests/fixtures/ossie/tpcds_semantic_model.yaml` or `examples/chinook.semantic_model.yaml`; exit codes; a table of every problem code `checks.py` and `lineage.py` can emit (`SCHEMA`, `UNKNOWN_VERSION`, `UNKNOWN_REFERENCE`, `OPAQUE_EXPRESSION`, `SQL_PARSE`, `DUPLICATE_NAME`, `UNKNOWN_KEY`, `UNKNOWN_DATASET`, `UNKNOWN_FIELD`, `JOIN_ARITY`, `JOIN_NOT_ON_KEY`, `NO_JOIN_PATH`, `METRIC_CYCLE`, `AMBIGUOUS_SOURCE`, `UNDESCRIBED`, `UNJOINED_DATASET`, `NO_METRICS`) with severity and what to do; the limits on queries (rows, time, free disk) and the write rules of `draft --enrich`. Verify by running every offline command in the guide as written (those that need a model are marked and not run), and by checking with `grep` that each code in `src/datagraf/checks.py` and `lineage.py` appears in the table.
- [x] 3.3 Link the guide from the README and from `docs/DEV/plan.md`; verify the links resolve (`ls` the targets).

## 4. Close out the review

- [x] 4.1 Add a status section to `docs/DEV/review-by-opus-5-5.md` dated at the time of writing: B1 to B3 and the implicit-join, alias, cycle and ambiguous-source items closed by `data-graph__harden-model-checks` and `data-graph__tighten-draft-write`, the setup, guide and graph-build items closed by this change, and still open: the `table_of` fallback at query time, `words()` stemming (decided to leave), model-scoped metrics in `profile` / `draft.check`, `profile` sampling past 1M rows. Verify by reading the diff against the code.
- [x] 4.2 Run `pytest` (all pass, count unchanged except the new test), `openspec validate "data-graph__tidy-docs-and-graph-builds" --strict --store graph-store`, and `dgr validate tests/fixtures/ossie/tpcds_semantic_model.yaml` (0 errors).

## Workflow follow-up

- Commit and push the store first (subject `data-graph__tidy-docs-and-graph-builds: ...`), then the code repo without `CLAUDE.md`; ask before pushing either.
- Archive the change once the code is merged.
