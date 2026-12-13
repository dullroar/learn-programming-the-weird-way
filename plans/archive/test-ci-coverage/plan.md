---
gist: "Read me when: you need to shorten the learn-programming-the-weird-way test gate and preserve coverage."
---

# English book, exercise sandbox and release gates

Reduce repeated parsing, fixture construction and equivalent assertions where the measurements support it. Preserve the existing full test and release paths. The [goal](goal.md) specifies what must pass.

## Baseline at 119f4da2162ae6ffa9238e934f0b54fcc8dc5149

Default branch `master`. These entries come from the tracked tree. Confirm branch protection, exact checks, timings and the complete local inventory in step 01.

- [.github/workflows/pdf-release-gate.yml](../../../.github/workflows/pdf-release-gate.yml) runs on pull_request, push, workflow_dispatch with jobs pdf-release. Entry points include `python3 scripts/plan_preflight.py --all`.
- [.github/workflows/sandbox-gate.yml](../../../.github/workflows/sandbox-gate.yml) runs on workflow_dispatch with jobs Scope check, Linux sandbox, Windows runner.

Trace `lessons/book/build.py`, the book tests and sandbox selection through book YAML and repository metadata, diagram inventory, lesson paths and exercise IDs. Count reads across check and build steps for a single release candidate. Compare link and outline assertions and pass a validated manifest to consumers when it preserves formatting and diagnostics.

Keep dependencies, PDFs, EPUBs, generated diagrams, accessibility and output lint, and sandbox self-tests and platform lanes. Each distinct edition, language runtime, and exercised sandbox contract keeps its own evidence. Time rendering separately from output verification.

## Steps

| Step | Evidence | Depends on |
| --- | --- | --- |
| [01-baseline](steps/01-baseline.md) | Test inventory, timing and candidate duplicate list | None |
| [02-reuse](steps/02-reuse.md) | Assertion map, parser counts and fixture isolation | 01-baseline |
| [03-guidance](steps/03-guidance.md) | Maintenance instructions and review decisions | 02-reuse |
| [04-verify](steps/04-verify.md) | Coverage, workflow parity and full gate results | 03-guidance |

## References

- [Ralph runner efficiency](https://github.com/dullroar/ralph-looper/pull/29) and [template efficiency](https://github.com/dullroar/repo-template/pull/13) show fixture reuse, full discovery and verification on the exact candidate.
- [LOS performance](https://github.com/dullroar/reg-driven-los-poc/pull/12) describes the baseline, assertion map and common gate. `compliance_poc` local commit `94da1e6b6530eb492391865dff952a411560dfc6` is the source prototype for counting parses, protecting mutations and refreshing changed input.
- [Ralph review workflow](https://github.com/dullroar/ralph-looper/pull/28) and [template guidance](https://github.com/dullroar/repo-template/pull/12) describe the implementation order, fresh review, decisions and shortcut log.
