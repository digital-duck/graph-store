---
name: graph-store
description: How to add OpenSpec changes and specs for a repo to the shared graph-store store (zinet, app-graph, graflang, work-graph, book-graph, data-graph, cve-coder). Use whenever you explore, propose, apply, archive or NAME an OpenSpec change or capability in a repo whose openspec/config.yaml has `store: graph-store`, when adding a new repo to the store, or when the user says "graph-store" or "add a change to the store". Use it together with the openspec-* skills; it supplies the naming and commit rules they do not know.
allowed-tools: Bash(openspec:*), Bash(git:*)
compatibility: Requires openspec CLI 2.3+ and graph-store registered on this machine (`openspec store list`).
---

graph-store is one git repo (`~/openspec/graph-store`, remote `git@github.com:digital-duck/graph-store.git`) holding the OpenSpec
specs and changes of several code repos. Its README is the source of truth for the repo table and the naming rules; read it if
anything here seems out of date.

## 1. Before you write anything

1. Confirm the repo uses the store: `grep '^store:' openspec/config.yaml` must print `store: graph-store`, and `openspec context`
   must say `Using OpenSpec root: graph-store`. If not, stop: the repo is not integrated (see "Adding a repo").
2. Your repo name `<repo>` is the directory name of the git root (`basename "$(git rev-parse --show-toplevel)"`). It must be a row
   in the store README table. qigong is deliberately not in the store.
3. Look at the store checkout: `git -C ~/openspec/graph-store status -sb`. Pull (`git pull --ff-only`) when it is behind and clean.
   If it has uncommitted changes you did not make (another session may be working), tell the user before writing.
4. `openspec list` shows the changes of EVERY repo. Yours are the ones starting with `<repo>__`; ignore the rest.

## 2. Naming (one flat tree, so names carry the repo)

| Thing | Format | Example |
|---|---|---|
| Change | `<repo>__<kebab-change>` | `graflang__fix-parser-errors` |
| Archived change | `<date>-<repo>__<kebab-change>` (the CLI adds the date) | `2026-12-10-zinet__code-review` |
| Capability | `<repo>/<capability>`, kebab-case | `zinet/graph-loading` |

- The separator is TWO underscores. The change part is kebab-case and never contains `_`, so everything after the last `__` is the change.
- A capability describes durable behaviour (`mobile-auth`), not the work in a change. A contract shared by several repos may sit at the
  top level (`specs/<capability>/`); ask the user before creating one.
- In a proposal's Capabilities section and in delta files use the full path: `specs/<repo>/<capability>/spec.md`. To modify an
  existing capability, use its exact existing path under the store's `openspec/specs/`.

## 3. Adding a change

Run the usual openspec workflow (`/openspec-explore`, `/openspec-propose`, `/openspec-apply-change`, `/openspec-archive-change`)
from inside the code repo, with the name above, for example `openspec new change "graflang__fix-parser-errors"`. Artifacts are
written into the store; code edits go in the code repo. Validate with `openspec validate "<change>" --strict` and
`openspec validate --specs --strict`.

- Do not edit the store's `openspec/config.yaml` for one repo's needs: it applies to every repo. Repo-specific constraints go in
  that repo's `CLAUDE.md`. Put a change in the store `config.yaml` only if it is true for all repos, and tell the user.
- Say the change name in code commits and docs (`graflang__fix-parser-errors`), not a local path: the change does not live in the repo.
- Tasks that touch code verify against the code repo's own tests; run them from the repo, not from the store.

## 4. Commits (the store has its own history)

- Commit the store and the code repo separately. Store commit subject: `<repo>__<change>: <what changed>` (for example
  `graflang__fix-parser-errors: add proposal and design`).
- OpenSpec never pulls or pushes. Order matters: commit and push the store FIRST, then the code repo, so a code commit never names
  a change the remote does not have. Ask before pushing either one.
- Before committing in a code repo, run `git status`: if it is mid-merge or mid-rebase, do not commit; tell the user. A pathspec commit
  fails during a merge, and a plain commit then silently concludes the merge.
- Stage only your own files. Code repos often hold the user's unrelated uncommitted work.
- Another session may write to the store at the same time. Different change folders do not conflict; pull before you commit.

## 5. Adding a repo to the store

1. `openspec/config.yaml` in the repo, holding only:
   ```yaml
   store: graph-store

   schema: spec-driven
   ```
   If the repo already has local `openspec/specs` or `openspec/changes`, they win over the `store:` line, so move them first.
2. Migrate any local content into the store under the naming rules above (rename changes `<repo>__...`, nest capabilities under
   `<repo>/`, fix the paths named inside proposals and tasks), `git rm` the local copies, then
   `openspec validate --all --strict --store graph-store`. Fix any docs that named the old local path.
3. Add the repo to the README table in the store (status, link, note). Commit and push the store, then the repo (pointer file).
4. The skills are global (`~/.claude/skills`); there is no need to run `openspec init` in the repo.

## 6. Another machine

```bash
git clone git@github.com:digital-duck/graph-store.git ~/openspec/graph-store
openspec store register ~/openspec/graph-store
pipx install ~/openspec/graph-store        # or: pip install ~/openspec/graph-store
graph-store install-skill                  # links ~/.claude/skills/graph-store to the store checkout
graph-store status                         # openspec, store and skill all in place?
```

`graph-store install-skill --force` replaces an existing copy; `--mode copy` copies instead of linking. Without the CLI:
`ln -sfn ~/openspec/graph-store/skills/graph-store ~/.claude/skills/graph-store` (remove a real directory at that path first).
The skill's source of truth is `skills/graph-store/SKILL.md` in the store repo: edit it there, commit and push it with the store.
