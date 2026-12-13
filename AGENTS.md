# Agent guidance

This repository contains the book, study guides, curriculum and exercise sandboxes. Follow the existing publication and sandbox contracts.

<!-- BEGIN SHARED IMPLEMENTATION RULE -->
## Implementation rule

Before planning or changing code, confirm the need and trace the callers and data. Choose a solution in this order: existing repository code, standard library or platform features, installed dependencies, then a small complete implementation. Justify each new dependency, abstraction or option with a current requirement. Remove obsolete code when the contract permits it. Preserve security, accessibility, validation, error handling, correctness and effective tests.
<!-- END SHARED IMPLEMENTATION RULE -->

## Test setup and ownership

- Load and validate shared immutable inputs once per run or isolated worker. Give each test its own mutable files, state and environment. A run-local snapshot must not leak into a later invocation.
- Check existing assertion owners before adding tests. Keep independent inputs, failures and execution boundaries. Before retiring an assertion, map it to a retained owner and update every covered requirement and gate.
- Keep book, study-guide and curriculum output checks, diagram rendering, PDF lint and sandbox platform evidence distinct.

## Verification

The authoritative PDF release gate and its pinned dependencies are in [.github/workflows/pdf-release-gate.yml](.github/workflows/pdf-release-gate.yml). With those dependencies and the pinned renderer available, run its checks from the repository root:

```sh
set -e
python3 scripts/plan_preflight.py --all
python lessons/book/build.py --check
python lessons/study-guides/build.py --check
python lessons/curriculum/build.py --check
for test in cs study_guides curriculum editorial repo_links repo_identity outline chapter_references diagrams document_links; do
    python "lessons/book/test_${test}.py"
done
python lessons/book/build.py --check-diagrams
python lessons/book/test_pdf_lint.py
artifacts=lessons/book/out/pdf-lint/ci-release
status=0
python lessons/book/build.py --release --artifacts-dir "$artifacts" || status=1
python lessons/study-guides/build.py --release --artifacts-dir "$artifacts" || status=1
python lessons/curriculum/build.py --release --artifacts-dir "$artifacts" || status=1
exit "$status"
```

Also run the local plan-preflight tests with `python3 -m unittest discover -s tests -v` when changing preflight. See [the book build instructions](lessons/book/README.md) for local setup and the difference between source checks and the full render gate.

Record `git rev-parse HEAD`, working-tree status, commands and results. For a PR, compare the exact PR head with the hosted run's head and checkout, and verify each required job's conclusion; recheck after a head change. Missing, stale, skipped, neutral or failed evidence is not success. Report skips and reasons; a skipped required check does not prove it passed. The [sandbox gate](.github/workflows/sandbox-gate.yml) is a separate `workflow_dispatch` workflow, with its own Linux and Windows evidence; do not substitute it for the PDF release gate.
