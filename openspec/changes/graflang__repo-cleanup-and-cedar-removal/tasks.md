# Tasks

## 1. Test reliability (A)
- [ ] 1.1 Reproduce the `tool_embeddings` v1/v2 mismatch twice; confirm whether the cause is run-to-run noise
- [ ] 1.2 Make that comparison tolerant or deterministic; verify the test passes three runs in a row
- [ ] 1.3 Run `pytest` in the `graf` env without `-x`; record failures and `--durations=15`; verify nothing else fails or file each

## 2. Repo hygiene (B)
- [ ] 2.1 List tracked run artifacts; check no test or doc reads them as fixtures
- [ ] 2.2 `git rm --cached` them and extend `.gitignore`; verify `git status` is clean after a test run and the suite passes

## 3. Delete the Cedar compiler (C)
- [ ] 3.1 Grep for every reference to `grafc.cedar`; remove the package, its tests and the references
- [ ] 3.2 Update CLAUDE.md and docs; verify `graf compile --lang rust --dry-run` and the suite pass

## 4. Docs and gaps (D, E)
- [ ] 4.1 Align README claims with the code (Rust compile, Cedar enforcement)
- [ ] 4.2 Add a MUTATE example recipe with a test; verify `graf validate` and the test pass
- [ ] 4.3 Reword gaps #7, #8, #26; mark #5 and #18 closed in `readme-design.md`

## 5. Finish
- [ ] 5.1 `openspec validate "graflang__repo-cleanup-and-cedar-removal" --strict`; commit the store first, then the repo, naming the change
