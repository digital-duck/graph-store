## Context

`spl3/cli.py` (5,585 lines, ~60 commands; found by walking the Click tree 2026-12-07). Already separate and registered via `main.add_command`: `cache` (`spl3/cache/cli.py`), `docs` (`spl3/docs/cli.py`), `splc` (`spl3/splc/cli.py`). Approximate sizes of what remains: `util` converters ~1,500 lines (incl. `format_spl`, `fix_mermaid_syntax` 141, three large prompt strings), `experiment` ~400, `run` + `_run_workflow` ~350, `configure` + dotenv helpers ~400, `compare`/`compare-bom`/`judge`/`show`/`vibe`/`migrate` ~1,000, `hub`/`workflow`/`test`/`code-rag`/`text2spl`/`tool-api`/`validate` ~800, shared plumbing ~100.

Compatibility surface found: entry point `spl3 = "spl3.cli:main"`; imports of `main`, `_resolve_llm`, `_parse_llm_spec`, `_open_code_rag` in tests; `spl3/splc/cli.py` and `spl3/docs/cli.py` import from `spl3.cli`; `cookbook/run_all.py` and `cookbook/spl2spec_batch.py` run `python -m spl3.cli`.

## Goals / Non-Goals

**Goals:** smaller modules by command group; a test guard that makes the refactor provable; no behavior change.
**Non-Goals:** deleting dead code, touching `spl/cli.py`, changing command behavior or help text, adding behavioral tests per command.

## Decisions

- **Guard first.** `tests/test_cli_surface.py` walks `main`'s Click tree and compares a JSON snapshot (command path, parameters with opts/type/default/required/help, command help) to a committed golden file, plus a `--help` run per command. Rationale: `tests/test_cli.py` covers `spl.cli` and most `spl3` commands have no tests, so this is the only guard available. The golden file is generated from the current code before any move, then must stay byte-identical until the end.
- **Layout "hybrid".** Package `spl3/cli/` holds `main`, shared plumbing and the core commands; large self-contained groups get their own modules (as `cache`/`docs`/`splc` already do). Alternatives considered: one module per command in a flat package (simplest but 60 tiny files), and all feature-local `cli.py` files (scatters CLI code across the tree).
- **Module placement for the big groups.** `util` converters in `spl3/cli/util_*.py` (mermaid, graph, image, pdf) registered into one `util` group; `experiment`, `judge`, `compare`, `vibe`, `migrate`, `show` as modules in `spl3/cli/`. Whether `judge`/`compare` live in the existing `spl3/judge/` and `spl3/compare/` packages instead is deferred to task time: decide by checking whether those packages already import from `spl3.cli`.
- **Shared plumbing in `_common.py`**, re-exported from `spl3/cli/__init__.py` so `from spl3.cli import _parse_llm_spec` keeps working. `spl3/splc/cli.py` currently imports `_parse_llm_spec` lazily from `spl3.cli`; point it at `spl3.cli._common` to avoid a cycle.
- **Group registration** stays in `__init__.py` (explicit `main.add_command` per group), so the command tree is readable in one place.
- **`__main__.py`** calls `main()` so `python -m spl3.cli` still works.
- **Move code verbatim.** No renames, no cleanups; moved functions keep their text so diffs are reviewable with `git diff --color-moved`. Dead code stays and is listed for a follow-up change.
- **Order of extraction:** package conversion with all code in `__init__.py` first (proves import/entry-point compatibility), then `_common.py`, then groups from least to most coupled: `configure`, `experiment`, `util` converters, `compare`/`judge`/`show`, `vibe`/`migrate`, `code-rag`/`text2spl`/`tool-api`, `hub`, `run` last (core, most imported).

## Risks / Trade-offs

- Module-level state moves with the code: `_log`, `_SPL_LOG_DIR`, `_CONFIG_SOURCES`, `_VIBESCOPE_CANDIDATES` and the three prompt strings. Tests that patch these in `spl3.cli` would stop working. None found in `tests/`, but re-check at each step.
- Imports done at module top-level can change import order and startup time. Keep the lazy imports the code already uses; do not hoist.
- `click` decorators (`@llm_options`) wrap callbacks, so introspection shows the decorator module; the snapshot compares parameters, not source files, so this is fine.
- A snapshot generated from help text will also catch accidental docstring edits. That is intended.

## Open Questions

- Do `spl3/judge/` and `spl3/compare/` already depend on `spl3.cli`? (decides module placement; check in task 1.)
- Should the snapshot include hidden commands and deprecated aliases? Assumed yes.
