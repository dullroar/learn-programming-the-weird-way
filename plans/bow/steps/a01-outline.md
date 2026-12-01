---
id: a01-outline
status: done
depends_on: [f01-faults]
touches:
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - CONTRIBUTING.md
  - TRANSLATING.md
  - house-style.md
  - plans/bow/records/**
  - "*.css"
  - plans/bow/steps/a01-outline.md
lane: none
gate: test -s plans/bow/records/a01-outline.md && grep -q '^mechanism: ' plans/bow/records/a01-outline.md && grep -q '^concept-chapter-1-prints-as: 1$' plans/bow/records/a01-outline.md && python3 lessons/book/build.py --check && ( for t in lessons/book/test_cs.py lessons/book/test_curriculum.py lessons/book/test_diagrams.py lessons/book/test_document_links.py lessons/book/test_editorial.py lessons/book/test_repo_identity.py lessons/book/test_repo_links.py lessons/book/test_study_guides.py; do python3 $t > /dev/null 2>&1 || { echo "FAIL $t"; exit 1; }; done ) && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T18:37:07Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Give the book an outline: parts, and chapter numbers that follow them

Decision `b01-outline` in `plans/bow/records/o01-decisions.md` is the target. Read it now.

Today the printed book numbers 34 top-level sections in one list: 1 "Intro", 2 "By goal", 3 "By computer science concept", 4 to 13 the concept chapters (source files `01` to `10`), 14 "By language", 15 to 29 the language lessons, 30 "By solution pattern", 31 "Problems overcome", 32 "Blocking problems", 33 "Exercises", 34 "Answer key".

## Change

1. **Find the mechanism first.** Read `lessons/book/README.md`, `lessons/book/build.py` and the style sheets and templates under `lessons/book/`. Find where the chapter numbers of the PDF, the EPUB and the HTML come from (the document converter, a style-sheet counter, or the build script), where the order of the sections is set, and how a section can be left out of the numbering. Write it in the record as `mechanism: <one sentence>`.
2. **Implement the outline of decision `b01-outline`:** parts I to IV with a visible part title in the contents and in the text; the introduction and the four maps without a chapter number; concept chapters 1 to 10; language lessons 11 to 25; "Problems overcome" 26 and "Blocking problems" 27; "Exercises" 28 and "Answer key" 29. The PDF, the EPUB and the HTML must agree.
3. **Section numbers inside a chapter** (for example 27.3) follow the new chapter number.
4. **The build must own the numbers.** Add to the build one function that returns the printed number of each chapter (from the same data that orders the book), and a command that prints the outline: `python3 lessons/book/build.py --outline` (part, number or "no number", title, source file, one line each). Step `a02` uses it.
5. **Tests.** Add tests to the test file that fits (`lessons/book/test_editorial.py` or a new `lessons/book/test_outline.py`; if new, add it to the workflow list only if the workflow lists test files one by one, and say so in the record, because the workflow is outside `touches`): concept chapter N has the printed number N for N from 1 to 10; no map and no introduction has a number; the parts are in order; the numbers have no gap.
6. **Text that describes the outline.** The introduction, `lessons/README.md`, the root `README.md` and `lessons/book/README.md` describe how the book is arranged. Make each agree with the new outline. Do not change chapter-number references in running text here: step `a02` does that with the new command.
7. Do not build the PDF in this step. Run `python3 lessons/book/build.py --check` and the HTML output it writes (`lessons/book/out/weird-way.html`): read the contents list in that file and compare it with the decision.
8. `plans/bow/records/a01-outline.md`: `mechanism:`, the output of `--outline`, the files changed, the tests, the line `concept-chapter-1-prints-as: 1`, and each difference from the decision with its reason.

If the mechanism cannot give an unnumbered section or a part without a large change of the build, stop after item 1, write the options in "Resume notes" and commit. Do not guess.

## Do not change

- Files outside `touches`. The `gate` command. A program under `src/` (only its README).

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
