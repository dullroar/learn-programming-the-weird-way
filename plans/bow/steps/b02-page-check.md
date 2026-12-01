---
id: b02-page-check
status: done
depends_on: [b01-version-and-rebuild]
touches:
  - plans/bow/records/b02-page-check.md
  - plans/bow/steps/b02-page-check.md
lane: none
gate: test -s plans/bow/records/b02-page-check.md && grep -q '^result: pass$' plans/bow/records/b02-page-check.md
agent: operator
claimed_by: operator
claimed_at: "2026-12-01T18:52:46Z"
evidence: gate passed 2026-12-01 (operator step, driver-verified)
---
# Operator: a reader with the PDF tools looks at the pages

The loop agents cannot run the PDF tools. The plan manager starts a reader that can. The reader fixes nothing.

The reader looks at these things in the three PDFs and writes `plans/bow/records/b02-page-check.md`:

- The contents of the book: parts I to IV, the introduction and the four maps with no number, concept chapters 1 to 10, language lessons 11 to 25, chapters 26 to 29. The same numbers at the chapter headings in the text and in the running heads.
- 20 references to a chapter number, across the book, the study guides and the curriculum: each one opens the chapter that it names. All rows of the table "Book chapters" of the study guides.
- The Spanish paragraph: once in each PDF, near the front, formatted (bold, italics, a working link, no raw marks), and each link is the matching document.
- The rubric: the text and the table agree.
- The eight corrected source issues, each at its place.
- A sample of 12 pages of the book and 8 of the guides for damage from the new outline: a broken heading level, a wrong cross-reference, a diagram or a table that moved off the page.
- The record ends with `result: pass` or `result: fail`. It is `fail` if a number in the contents differs from the decision without a recorded reason, a sampled reference opens the wrong chapter, the paragraph is missing or raw, the rubric does not add up, or text is lost.

## Do not change

- Files outside `touches`. The `gate` command. A program under `src/` (only its README).

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
