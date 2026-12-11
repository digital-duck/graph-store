# Tasks

Run tests from the data-graph repo with the `graf` environment's Python (`/home/gongai/anaconda3/envs/graf/bin/python -m pytest`); the default `python` has no `datagraf` or `zinet`. Baseline: 102 pass.

## 1. Metric cycles (`data-graph/model-checks`)

- [ ] 1.1 Add a failing test in `tests/test_model_lineage.py` with two model-scoped metrics `m1 = m2 + 1`, `m2 = m1 + 1`, and one for a cycle through dataset-scoped metrics; verify both fail before the fix.
- [ ] 1.2 Detect cycles among metric nodes of the lineage graph and report `METRIC_CYCLE` (error) from `checks.model_problems`, naming the metrics on the cycle; verify the 1.1 tests pass and the test for non-cyclic dependent metrics reports nothing.
- [ ] 1.3 Verify with the CLI: `dgr validate` on a cyclic model file exits 1 and prints `METRIC_CYCLE`; all fixtures under `tests/fixtures/` still validate with the same error counts.

## 2. Ambiguous sources (`data-graph/model-checks`)

- [ ] 2.1 Add tests: `sales.orders` + `archive.orders` warns `AMBIGUOUS_SOURCE`; two datasets on the exact source `orders` do not; verify they fail first.
- [ ] 2.2 Add the check to `checks.model_problems` as a warning (exit code unchanged); verify the tests pass and the fixtures' warning counts do not change.

## 3. Joins and scoped aliases in `ask.check_sql` (`data-graph/ask-sql-check`)

- [ ] 3.1 Add tests in `tests/test_recipes.py` (the suite's `shop` database) for each scenario of both requirements: comma join declared and undeclared, `USING`, declared `ON` unchanged, the same alias in two subqueries, and an outer alias reused in a subquery; verify the new ones fail first.
- [ ] 3.2 Resolve aliases per query scope in `check_sql` (use sqlglot's scope traversal) instead of one dict for the statement; verify the alias scenarios pass and existing `uses` assertions are unchanged.
- [ ] 3.3 Compare comma-join `WHERE` equalities and `USING` columns with the declared relationships, producing the same warning text as `ON` joins; verify the join scenarios pass.
- [ ] 3.4 Run `dgr bench` scoring paths offline (the `bench` tests) and the full suite; verify no benchmark or recipe test changed outcome.

## 4. Docs and checks

- [ ] 4.1 Update `CLAUDE.md` test count and the `checks.py` / `ask.py` layout lines if they change, and note the new codes in `docs/DEV/plan.md`'s `dgr check` row; verify by reading the diff.
- [ ] 4.2 Run `pytest` (all pass), `openspec validate "data-graph__harden-model-checks" --strict --store graph-store`, and `dgr validate tests/fixtures/ossie/tpcds_semantic_model.yaml` (0 errors).

## Workflow follow-up

- Commit and push the store first (subject `data-graph__harden-model-checks: ...`), then the code repo; ask before pushing either.
- Archive the change once the code is merged.
