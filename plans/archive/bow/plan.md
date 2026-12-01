---
gist: "Read me when: you work on a step of plan bow (cross-edition paragraphs, the outline of the book, the rubric, seven English faults)."
---

# Plan: bow

Read `goal.md` first. The owner's decisions are in `records/o01-decisions.md`. The agents read the `bNN-...:` lines of that file.

## Rules for every step

1. **Scope.** Change only the files in `touches` of your step. The steps of this plan have a wide scope (`lessons/**`, `docs/**`), because a change of the outline regenerates many files. This is not a licence to change other text. Change what your step names, and the files that the build regenerates because of it.
2. **Generated files.** `lessons/cs/*.md`, `lessons/index.md`, the blocks between `BEGIN GENERATED` and `END GENERATED`, and the PDF and EPUB files are generated. Never edit them by hand. Edit the source (`lessons/cs-source/`, an entry README, a build script under `lessons/book/`) and run `python3 lessons/book/build.py --generate`. Read `lessons/book/README.md` first.
3. **Checks before each commit.** `python3 lessons/book/build.py --check`, then each `lessons/book/test_*.py` that your change can touch, then `git diff --check`. `lessons/book/test_pdf_lint.py` needs the Mermaid CLI: run `npm ci --prefix lessons/book/diagrams` once if it is missing.
4. **A test that now forbids the right result.** You may change a test or a lint only so that it accepts the decided result of this plan (for example the new chapter numbers, or the one Spanish paragraph). Keep the change narrow. Never delete a test. Never relax a check for text that is not the target of your step. List each such change and its reason in your record.
5. **Style.** `house-style.md` governs English prose. The Spanish paragraphs of step `x01` are fixed text in the decision record: copy them exactly.
6. **Facts.** Do not change a fact, a number, a condition or a warning of the book, except the ones that a step names.
7. **What you cannot run.** Your shell has no network, no PDF tools (`pdftotext`, `pdftoppm`) and no `git` access to other folders. The driver runs the gate with all tools. If a step needs one of these, write what you need in "Resume notes" and stop. Do not work around a denial.
8. **Records.** Each step writes `plans/bow/records/<step>.md` in Simplified Technical English: what changed, where, the checks and their results.

## Steps

| Step | Who | Goal | Depends on |
| --- | --- | --- | --- |
| [o01-decisions](./steps/o01-decisions.md) | operator | The owner's decisions (already filled). | none |
| [v01-verify-two-claims](./steps/v01-verify-two-claims.md) | operator | Two technical claims are checked against the documentation, by a session with network access. | o01 |
| [f01-faults](./steps/f01-faults.md) | agent | Correct the rubric arithmetic and the seven faults. | v01 |
| [a01-outline](./steps/a01-outline.md) | agent | Parts, chapter numbers 1 to 10 for the concept chapters, index pages that are not chapters. | f01 |
| [a02-chapter-references](./steps/a02-chapter-references.md) | agent | Every reference to a chapter number agrees with the printed book. A test proves it. | a01 |
| [x01-other-edition](./steps/x01-other-edition.md) | agent | One Spanish paragraph near the front of the README and of each document. | a02 |
| [b01-version-and-rebuild](./steps/b01-version-and-rebuild.md) | agent | Version 6, build twice, run every test and every workflow command that can run here. | x01 |
| [b02-page-check](./steps/b02-page-check.md) | operator | A reader with the PDF tools looks at the pages. | b01 |

## Risks

- **The numbering is in the print layer.** The chapter numbers may come from the PDF build (style sheet counters or the document converter), not from the Markdown. Step `a01` finds the mechanism first and records it.
- **Anchors and links change** when a heading or its level changes. `build.py --check` verifies internal links.
- **Translators.** The Spanish edition follows this outline. Step `x01` adds the rules for translators to `TRANSLATING.md`.
