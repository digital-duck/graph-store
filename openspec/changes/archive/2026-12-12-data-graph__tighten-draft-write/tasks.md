# Tasks

Run tests from the data-graph repo with the `graf` environment's Python (`/home/gongai/anaconda3/envs/graf/bin/python -m pytest`); the default `python` has no `datagraf` or `zinet`. Baseline: 114 pass. Tests never write outside `tmp_path`; the home-directory cases check only that a path is refused, never write there.

## 1. Which paths may be written (`data-graph/draft-write`)

- [x] 1.1 Add tests in `tests/test_recipes.py` for the path scenarios: a non-YAML name (`notes.txt` under `tmp_path`), a hidden folder and a hidden file under `tmp_path`, a symlink in `tmp_path` into a hidden folder in `tmp_path`, `.YML` accepted, and `write_root_ok(Path.home() / ".bashrc")` false; the recipe cases assert `refused`, `E_WRITE_REFUSED` and zero model calls; verify the new refusals fail first.
- [x] 1.2 In `draft.write_root_ok` require a `.yaml` / `.yml` suffix (any case) and refuse a resolved path with a component starting with `.` below home or the temporary folder; verify the 1.1 tests pass and the existing `test_refused_before_any_model_call` and `test_valid_draft_is_written` still pass.
- [x] 1.3 Make the refusal say why: update the `why_refused` text in `ossie_draft.graph.yaml` and the comment in `policies/write.cedar` to name the suffix and hidden-location rules; verify with a recipe test that the refusal output mentions `.yaml`.

## 2. Overwrite checked when writing (`data-graph/draft-write`)

- [x] 2.1 Add tests: `D.write(candidate, path)` raises and keeps an existing file when `overwrite` is not yes; replaces it when yes; and a recipe run in which the file is created after `draft_plan` ran (use a scripted model whose `generate()` creates the file) ends without replacing it; verify they fail first.
- [x] 2.2 Add an `overwrite` parameter (default no) to `draft.write` and `steps.write_model`, refuse an existing file without it, and pass `overwrite: $in.overwrite` into the write node's `in` and `ports` in `ossie_draft.graph.yaml`; verify the 2.1 tests pass, the graph still validates (`test_recipes_validate`), and `test_existing_file_needs_overwrite` still passes.

## 3. Docs and checks

- [x] 3.1 Update the `ossie_draft` row of `docs/DEV/plan.md` (step 1 and step 6) with the suffix, hidden-location and write-time overwrite rules, and `CLAUDE.md`'s test count; verify by reading the diff.
- [x] 3.2 Run `pytest` (all pass), `openspec validate "data-graph__tighten-draft-write" --strict --store graph-store`, and `dgr validate tests/fixtures/ossie/tpcds_semantic_model.yaml` (0 errors).

## Workflow follow-up

- Commit and push the store first (subject `data-graph__tighten-draft-write: ...`), then the code repo; ask before pushing either.
- Archive the change once the code is merged.
