# Design

## A. Test reliability
First reproduce: run `tool_embeddings` v1 and v2 twice and diff. If the output varies run to run, compare rounded values
(or the shape and types) in `test_cookbook_pocketflow_v2.py` for that recipe only; do not loosen other recipes. Then run
`pytest` in the `graf` env without `-x`, record every failure, and fix or file each. Use `--durations=15` to find the slow tests.

## B. Untracking
`git rm -r --cached` the SQLite files, `*_status.json` at the root, `.spl/` run caches, `experiments/**/output-*`,
`cookbook_pocketflow/**/output/`. Check first that no test or recipe reads a tracked file as a fixture
(`experiments/code_pipeline/results/*.db` may be cited by its README; if so keep those and say so). Add the patterns to `.gitignore`.

## C. Cedar deletion
`grep -rn "grafc.cedar\|grafc/cedar"` for imports, CLI hooks, docs. Remove the package and its tests, then run the suite.
`graf compile --lang rust` must still work as the experimental stub. Update CLAUDE.md (architecture and Commands sections).

## D/E. Docs and gaps
README edits are wording only. The MUTATE example is a small recipe in `cookbook/` with a GUARD, validated by `graf validate`
and run under the `mock` adapter in a test. Update the gap table last.

## Risks
- Untracking a fixture breaks a test: mitigated by running the full suite after B.
- Deleting Cedar code that something imports: mitigated by grep and the suite after C.
