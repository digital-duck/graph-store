# graph-store

OpenSpec store for the graph-related repos. Specs and changes for every repo below live here, in one git repo, instead of in each
code repo's own `openspec/` folder. Each code repo keeps only a pointer (`store: graph-store` in its `openspec/config.yaml`).

## Repos

| Repo | Status | Notes |
|---|---|---|
| [zinet](https://github.com/digital-duck/zinet) | integrated / improved | the `graph.yaml` format shared by the others |
| [app-graph](https://github.com/digital-duck/app-graph) | integrated / improved | migrated from repo-local OpenSpec |
| [graflang](https://github.com/digital-duck/graflang) | integrated / improved | |
| [work-graph](https://github.com/digital-duck/work-graph) | integrated / improved | |
| [book-graph](https://github.com/digital-duck/book-graph) | integrated | |
| [data-graph](https://github.com/digital-duck/data-graph) | integrated | |
| [cve-coder](https://github.com/digital-duck/cve-coder) | integrated | |
| [spl-py](https://github.com/digital-duck/SPL.py) | integrated | SPL language and the `spl3` CLI (repo dir `SPL.py`; token `spl-py` avoids the dot in names) |

Not in this store: `qigong` (a phone app with its own spec set and rules; it stays repo-local).

**Note**
- 2026-12-10: run this prompt to review above codebases and improve using openspec
  - /openspec-explore review this codebase and plan fixes to improve it

## Naming convention

Every repo shares one flat `specs/` and `changes/` tree, so names carry the repo to stay unique.

| Thing | Format | Example |
|---|---|---|
| Change | `<repo>__<kebab-change>` | `app-graph__add-todo-sql-mobile` |
| Archived change | `<date>-<repo>__<kebab-change>` | `2026-12-10-zinet__code-review` |
| Capability (spec) | `<repo>/<capability>` | `zinet/graph-loading` |

- `__` (two underscores) separates the repo from the change. Repo names may contain `-` or a single `_`, and the change part is
  kebab-case with no `_`, so the split is unambiguous.
- A capability belongs to the repo whose behaviour it describes, so it sits in that repo's folder. A contract shared by several
  repos may live at the top level (`specs/<capability>/`) instead.
- Name capabilities for durable behaviour (`mobile-auth`), not for the work in a change.

## Layout

```
openspec/
  config.yaml                 shared schema, context and rules (applies to every repo)
  specs/
    <repo>/<capability>/spec.md
  changes/
    <repo>__<change>/         active changes
    archive/<date>-<repo>__<change>/
.openspec-store/store.yaml    the store's id (graph-store)
```

`config.yaml` is one file for the whole store, so keep its `context` and `rules` to what is true for every repo. Constraints that
belong to one repo (for example "never regenerate a golden file") go in that repo's `CLAUDE.md`.

## Using the store

On each machine, once:

```bash
git clone git@github.com:digital-duck/graph-store.git ~/openspec/graph-store
openspec store register ~/openspec/graph-store
```

In a code repo, once: put this in `openspec/config.yaml` (the repo keeps no `specs/` or `changes/` folders of its own):

```yaml
store: graph-store
```

Then use OpenSpec from inside the repo as usual (`openspec list`, `/openspec-explore`, `/openspec-propose`, `/openspec-apply-change`,
`/openspec-archive-change`). Commands print `Using OpenSpec root: graph-store (...)` when they run against the store.
Check the setup with `openspec context` and `openspec store doctor`.

## The `graph-store` skill and CLI

`skills/graph-store/SKILL.md` teaches Claude Code the naming and commit rules above, so a session in any integrated repo knows how to
add a change to the store. It is global (not per repo). The `graph-store` command installs it. On a new machine, copy and paste:

```bash
git clone git@github.com:digital-duck/graph-store.git ~/openspec/graph-store
openspec store register ~/openspec/graph-store
pipx install ~/openspec/graph-store        # or: pip install ~/openspec/graph-store
graph-store install-skill
graph-store status
```

Start a new Claude Code session afterwards so it picks the skill up.

- `graph-store install-skill` links `~/.claude/skills/graph-store` to the skill in your store checkout, so a `git pull` here updates it.
  With no registered checkout it copies the skill bundled in the package. Options: `--mode link|copy`, `--force` (replace what is
  there), `--dry-run`, `--skills-dir DIR`. It honours `$CLAUDE_CONFIG_DIR`.
- `graph-store status` checks that `openspec` is on `PATH`, that the store is registered, and that the skill is installed and current
  (exit 1 if not).
- Without cloning first: `pipx install git+ssh://git@github.com/digital-duck/graph-store.git` then `graph-store install-skill`. That
  installs a copy; after `pipx upgrade graph-store` run `graph-store install-skill --force` to refresh it.
- By hand, without the CLI: `mkdir -p ~/.claude/skills && ln -sfn ~/openspec/graph-store/skills/graph-store ~/.claude/skills/graph-store`.

The skill's source of truth is `skills/graph-store/SKILL.md` in this repo. Edit it here, commit and push it with the store.
Each integrated repo's `CLAUDE.md` also carries a short `## OpenSpec` section with the same rules.

Development: `pip install -e ".[dev]" && pytest`.

## Working rules

- OpenSpec never pulls or pushes. Pull before you start and push after you archive, or other checkouts show stale specs.
- Commit order: commit and push the store first, then the code repo, so a code commit never refers to a change the remote does not have.
- Name the store change in code commits and docs (for example `app-graph__add-todo-sql-mobile`); the change lives here, the code lives in the repo.
- Adding a repo: add the `store:` line to its `openspec/config.yaml`, move any existing specs and changes in under the naming
  convention above, update this README's table, and commit.
- The store is a beta OpenSpec feature; commands and file formats may change between releases.
