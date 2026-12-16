---
gist: "Read me when: you check how the full level of this repository was declared, which commands it holds and which checks run only in hosted CI."
---

# Declaration of the full level

base-commit: 30ee567026b835d81ac36fd447daa364951ff86e
runner-commit: 866c80f162ca8697a345dbeb5933a33c8434e8ce
validator: ok
full-level: passed
verdict: fresh

## Commands in `commands` (run on this host)

Source: `.github/workflows/pdf-release-gate.yml`. Times are from one run on this host.

| Command | Time |
| --- | --- |
| `python3 scripts/plan_preflight.py --all` | 0.03 s |
| `python lessons/book/build.py --check` | 2.3 s |
| `python lessons/study-guides/build.py --check` | 1.6 s |
| `python lessons/curriculum/build.py --check` | 0.4 s |
| ten `python lessons/book/test_<name>.py` tests (cs, study_guides, curriculum, editorial, repo_links, repo_identity, outline, chapter_references, diagrams, document_links) | 6.3 s together |

The longest run is about 6 s, so `timeout_minutes = 10` (the minimum).

## CI-only commands (`ci_only`)

These five commands need the Mermaid CLI, the pinned Chromium headless shell and `weasyprint==70.0`. This host does not have them. Hosted CI installs them in the PDF release gate workflow. The render and PDF gate runs only in hosted CI.

1. `python lessons/book/build.py --check-diagrams`
2. `python lessons/book/test_pdf_lint.py`
3. `python lessons/book/build.py --release --artifacts-dir lessons/book/out/pdf-lint/ci-release`
4. `python lessons/study-guides/build.py --release --artifacts-dir lessons/book/out/pdf-lint/ci-release`
5. `python lessons/curriculum/build.py --release --artifacts-dir lessons/book/out/pdf-lint/ci-release`

## Skipped checks

- The five CI-only commands above. Reason: the render toolchain is not on this host. Remaining risk: a diagram or PDF fault is not seen here. Next check: the hosted run of the PDF release gate on the exact head.
- `scripts/build_indexes.py` and `scripts/check_context.py` do not exist in this repository. Not run.

## Parity test

`tests/test_levels_parity.py` compares the workflow commands with `commands` plus `ci_only`. Known differences: the workflow `artifacts` variable and the ` || status=1` suffix, and the workflow setup lines (not checks).
