# Proposal

## Why

data-graph's checkers can say "fine" when the model or the SQL is not. A review of `src/datagraf/` (2026-12-10) found four such
cases: two metrics that reference each other pass `dgr validate` (reproduced: no error, though the lineage graph is cyclic);
`ask` checks only `JOIN ... ON` equalities against the model's relationships, so `FROM a, b WHERE a.x = b.y` and `USING` joins
pass silently; its alias map is one dict for the whole query, so a reused alias in a subquery maps to the wrong table; and two
datasets whose sources differ only in schema (`sales.orders`, `archive.orders`) are read as one table. A tool whose job is to
catch gaps should not have these. The earlier review (2026-11-25) left the implicit-join warning and the ambiguous source open.

## What Changes

- `dgr validate` / `dgr check` report a dependency cycle between metrics as an error (`METRIC_CYCLE`), naming the metrics on it.
- `dgr validate` / `dgr check` warn when two datasets' sources resolve to the same physical table by their last dotted part
  but are different names (`AMBIGUOUS_SOURCE`).
- `ask`'s SQL check compares implicit joins (`FROM a, b WHERE a.x = b.y`) and `USING` joins with the model's relationships,
  and warns, as it already does for `JOIN ... ON`.
- `ask`'s SQL check resolves each table alias within the query scope that declares it, so the same alias in different
  subqueries or CTEs stands for the right table in each.
- No change to exit codes, CLI flags, recipes or the benchmark.

## Capabilities

### New Capabilities
- `data-graph/model-checks`: what `dgr validate` and `dgr check` report about a semantic model's references, dependencies and
  sources.
- `data-graph/ask-sql-check`: what the `ask` recipe's check accepts, warns about and refuses in a model's SQL before it runs.

### Modified Capabilities

None. data-graph has no specs in the store yet; these two start with the requirements this change adds.

## Impact

- Code: `src/datagraf/checks.py` (cycle, ambiguous source), `src/datagraf/lineage.py` (cycle detection on the built graph, if
  placed there), `src/datagraf/ask.py` (`check_sql` join and alias handling).
- Tests: new cases in `tests/test_model_lineage.py`, `tests/test_checks_sqlite_cli.py` and `tests/test_recipes.py`.
- A model that has a metric cycle now fails `validate` (exit 1); that is the intended effect. No other existing behavior
  fails that passed before, except warnings that are new.
- Not in this change: draft-write hardening (`data-graph__tighten-draft-write`), model-scoped metrics in `profile` and
  `draft.check`, docs and setup notes.
