# Proposal

## Why

`dgr draft --enrich` writes a file chosen by the user, behind a Cedar GUARD (`policies/write.cedar`) and a second check in
`draft.write()`. A review of `src/datagraf/` (2026-12-10) found both layers looser than their docs say:
- the allowed area is all of `$HOME` plus the temporary folder, so `--enrich -o ~/.bashrc --overwrite` passes the guard and the
  file is replaced by a YAML document with a comment header; so are `~/.ssh/authorized_keys` and `~/.config/...`;
- `write()`'s docstring says it applies "the same rule" as the policy, but it applies only the location rule. The
  "an existing file needs overwrite" rule is checked once, in `draft_plan`, before the model calls. The model calls and repair
  rounds take seconds to minutes, so a file that appears in between is overwritten without any `overwrite` flag.

The recipe's `write_model` step is `risky: true` for exactly this reason; its checks should hold when the write happens.

## What Changes

- A drafted model is written only to a file ending in `.yaml` or `.yml`.
- A path is refused when any part of it below the user's home (or below the temporary folder) starts with a dot
  (`~/.bashrc`, `~/.ssh/x.yaml`, `~/.config/x/model.yaml`), judged on the resolved path, so a symlink into such a place is refused.
- `write()` applies the same rules the policy does, including: an existing file is not replaced unless `overwrite` is yes, checked
  at write time. The recipe passes `overwrite` to the write step.
- The refusal message (`why_refused`), the Cedar policy's comment, and `docs/DEV/plan.md` say the new rules.
- Unchanged: the recipe's graph shape, the GUARD, the `risky: true` step, exit codes, and the other recipe inputs.
  `dgr draft -o` without `--enrich` (a catalogue skeleton, no model) is the user's own direct command and is not changed here.

## Capabilities

### New Capabilities
- `data-graph/draft-write`: where, and under what conditions, the `ossie_draft` recipe may write the model it drafted.

### Modified Capabilities

None. data-graph's other specs (`model-checks`, `ask-sql-check`) are not affected.

## Impact

- Code: `src/datagraf/draft.py` (`write_root_ok`, `write`), `src/datagraf/steps.py` (`draft_plan`, `write_model`),
  `src/datagraf/recipes/ossie_draft/ossie_draft.graph.yaml` (the write node gets `overwrite`; the refusal text),
  `policies/write.cedar` (comment only).
- Tests: `tests/test_recipes.py` (the `ossie_draft` recipe tests).
- A path that worked before and now is refused: a model written to a hidden folder under home, or to a file not named `*.yaml` /
  `*.yml`. The refusal happens before any model call, with a message that says why.
- Not in this change: model-scoped metrics in `profile` and `draft.check`; docs and setup notes.
