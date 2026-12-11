# Design

## Catalog rebuild
`update_catalog(library, fn, *, fresh=False)`: with `fresh=True` it takes the lock but does not call `read_catalog`, and `fn`
gets `{"presses": []}`. Only `scan_library` passes it. Other writers keep the strict read, so a damaged file is never silently
treated as empty by an incremental update (the reason `read_catalog` raises).

## HEAD
`do_HEAD` stops delegating to `do_GET` for `/api/`: it checks Host, then answers 405 (with `Allow: GET, PUT`) for any `/api/`
path, and runs the static-file branch of `do_GET` for the rest. The static branch is split into a helper both use.

## Keys
Finding (task 2.2): dd-llm's adapters read `ANTHROPIC_API_KEY` etc. from `os.environ` when no `api_key=` is passed, and the
GraphLang recipe builds its adapter inside this process, so there is no seam to hand a key over explicitly. The Settings
keys therefore stay in this process's environment (as before, never on disk, never echoed). What changes: every child process
that has no use for them (`node` for PDF export, `npm ci`, `ollama list`) is started with `env=child_env()`, the environment
minus the four provider variables, whether typed on the Settings page or inherited. Recipe steps already get only
PATH/PYTHONUTF8 from GraphLang.

## Manifests
`spawn` order: write placeholder with `pid: null` -> `Popen` -> rewrite the placeholder with the pid, only if the manifest is
still the placeholder (`run == "starting"`). The "process gone" repair is split out of `readiness` into
`reap_dead(book)`, called at the start of `dispatch`. `readiness` computes the same answer without writing.

## Risks
- A child that dies between placeholder write and pid update looks RUNNING with no pid: `_alive(None)` is already False, so
  `reap_dead` converts it.
- `reap_dead` in `dispatch` only: `bgr status` may show "process gone" until the next `bgr next`; acceptable.
