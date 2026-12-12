## 1. Guard

- [ ] 1.1 Check whether `spl3/judge/` and `spl3/compare/` import from `spl3.cli`; record the placement decision in design.md
- [ ] 1.2 Add `tests/test_cli_surface.py`: Click-tree snapshot (paths, params, defaults, help) against `tests/data/spl3_cli_surface.json`, generated from the current code
- [ ] 1.3 Add the `--help` smoke test over every command path
- [ ] 1.4 Add a test that `python -m spl3.cli --help` matches `spl3 --help`, and that the re-exported names import
- [ ] 1.5 Run full `pytest`: green before touching any code

## 2. Package conversion

- [ ] 2.1 `git mv spl3/cli.py spl3/cli/__init__.py`, add `spl3/cli/__main__.py`; suite and snapshot unchanged
- [ ] 2.2 Extract `_common.py` (llm options/specs, `_resolve_llm`, `_make_out_stem`, run-log helpers) and re-export from `__init__`; repoint `spl3/splc/cli.py` and `spl3/docs/cli.py`

## 3. Extract groups (one commit each; snapshot must stay identical)

- [ ] 3.1 `configure` and its dotenv/config helpers
- [ ] 3.2 `experiment` and the `_exp_*` helpers
- [ ] 3.3 `util` converters (mermaid, graph, image, pdf) and their helpers/prompts
- [ ] 3.4 `compare`, `compare-bom`, `judge`, `show`
- [ ] 3.5 `vibe`, `migrate`
- [ ] 3.6 `code-rag`, `text2spl`, `tool-api`
- [ ] 3.7 `hub` (workflow, registry, peers, register)
- [ ] 3.8 `run`, `test`, `validate` and `_run_workflow`, leaving `__init__.py` as registration plus re-exports only

## 4. Docs and verify

- [ ] 4.1 Update `CLAUDE.md`, `docs/DEV/` mentions of `spl3/cli.py`, and `spl3/_skill/SKILL.md`
- [ ] 4.2 Confirm `cookbook/run_all.py --check` and one `python -m spl3.cli run ...` invocation still work
- [ ] 4.3 Full `pytest`: zero failures; snapshot identical to the one generated in 1.2
- [ ] 4.4 Run `openspec validate spl-py__split-spl3-cli`
