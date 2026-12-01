---
id: b01-version-and-rebuild
status: done
depends_on: [x01-other-edition]
touches:
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - CONTRIBUTING.md
  - TRANSLATING.md
  - house-style.md
  - plans/bow/records/**
  - "*.pdf"
  - "*.epub"
  - plans/bow/steps/b01-version-and-rebuild.md
lane: none
gate: test -s plans/bow/records/b01-rebuild.md && grep -q '^hashes-equal: yes$' plans/bow/records/b01-rebuild.md && grep -q '^all-book-tests: pass$' plans/bow/records/b01-rebuild.md && test "$(pdftotext -layout learn-programming-the-weird-way.pdf - | grep -c 'Prefieres leer en español')" -ge 1 && test "$(pdftotext -layout learn-programming-the-weird-way-study-guides.pdf - | grep -c 'Prefieres leer en español')" -ge 1 && test "$(pdftotext -layout curriculum.pdf - | grep -c 'Prefieres leer en español')" -ge 1 && test "$(pdftotext -layout curriculum.pdf - | grep -c 'four dimensions marked L')" -eq 0 && python3 lessons/study-guides/build.py --check && python3 lessons/curriculum/build.py --check && python3 lessons/book/build.py --check && ( for t in lessons/book/test_cs.py lessons/book/test_curriculum.py lessons/book/test_diagrams.py lessons/book/test_document_links.py lessons/book/test_editorial.py lessons/book/test_repo_identity.py lessons/book/test_repo_links.py lessons/book/test_study_guides.py; do python3 $t > /dev/null 2>&1 || { echo "FAIL $t"; exit 1; }; done ) && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T18:48:14Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Version 6: build the three documents twice and run every test

Decision `b05-version`: the book is version 6.

## Change

1. **The version.** Read `lessons/book/VERSIONS.md` for the rule and for the form of an entry. Change the version everywhere the build checks it: `book-version` and the title in `lessons/book/metadata.yaml`, the title page in `lessons/front-matter.md`, the `companion-to` line and the front matter of the study guides and the curriculum, the root `README.md`, and every test that names the version (search the tests for `v5`; `lessons/book/test_study_guides.py` has one). Add `## v6` to `VERSIONS.md`: the outline with parts, chapter numbers that agree in the three documents, the corrected rubric, the corrections from the cold read of the Spanish edition, and the pointer to the Spanish edition.
2. **The Mermaid CLI.** Run `npm ci --prefix lessons/book/diagrams` if it is not installed.
3. **Build** the three documents (`python3 lessons/book/build.py`, `python3 lessons/study-guides/build.py`, `python3 lessons/curriculum/build.py`; read `lessons/book/README.md` for the release options and the artifacts folder). Build two times, into two scratch folders if the scripts allow it, and compare the SHA-256 of the three PDF and three EPUB files. Copy one build to the root.
4. **Every test.** Run each `lessons/book/test_*.py`, with `lessons/book/test_pdf_lint.py`. Correct each failure at its cause. Then read both workflow files under `.github/workflows/` and run each of their commands that can run here. Write the list in the record with the result, and "not run here" with the reason for the others.
5. **The PDF lint** (`lessons/book/lint_pdf.py`): run it as the workflow does. Write the errors and warnings in the record. An error must be corrected.
6. `plans/bow/records/b01-rebuild.md`: the commands, the six hashes, `hashes-equal: yes|no`, `all-book-tests: pass|fail`, the page counts, the lint result, the workflow command list, and the line `commit-for-translators: the merge commit of this plan on master`.

## Do not change

- Files outside `touches`. The `gate` command. A program under `src/` (only its README).

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
