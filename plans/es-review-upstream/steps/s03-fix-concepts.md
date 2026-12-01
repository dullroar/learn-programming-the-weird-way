---
id: s03-fix-concepts
status: done
depends_on: [s02-fix-entry-readmes]
touches:
  - lessons/cs-source/**
  - lessons/cs/**
  - lessons/index.md
  - src/regex-pcre2/README.md
  - plans/es-review-upstream/records/s03-fix-concepts.md
  - plans/es-review-upstream/steps/s03-fix-concepts.md
lane: none
gate: test -s plans/es-review-upstream/records/s03-fix-concepts.md && python3 lessons/book/build.py --check && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "gate command passed (test -s record; build.py --check; git diff --check), 2026-11-30"
---
# Fix the confirmed source issues in the concept chapters

Rows of `plans/es-review-upstream/records/s01-verified.md` for this step: SI-019 to SI-027.

## Change

- Apply the fix of each row whose verdict is `confirmed` or `confirmed-reworded`. Skip the others.
- Change the smallest piece of text that corrects the claim. Keep the voice of the book (`house-style.md`): short sentences, active voice, no new jargon.
- When a row names two places with the same sentence (an entry README and the lesson page that copies it), change both. Search for the old sentence in the whole repository: `grep -rn "<a few words of the old sentence>" --include=*.md .`.
- `teaches:` in a README front matter must stay equal to the bold **Teaches you:** line (`house-style.md`).
- SI-020 is a sequence diagram. Either label it as a simplification or add the missing call. Choose the smaller change.
- SI-021 also names `src/regex-pcre2/README.md` line 104. Change both places.
- After the edits run `python3 lessons/book/build.py --generate`, then `python3 lessons/book/build.py --check`. A change to a README or to a concept source changes generated pages. Commit them with the edit.
- `plans/es-review-upstream/records/s03-fix-concepts.md`: one line for each row: fixed (with the file) or skipped (with the verdict).

## Done when

- Each confirmed row of this step is fixed in every place where the sentence occurs.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none). Note: `lessons/languages/regex.md` lines 61 and 113 repeat the old JIT claim (SI-021). It is outside `touches`. See the record.
