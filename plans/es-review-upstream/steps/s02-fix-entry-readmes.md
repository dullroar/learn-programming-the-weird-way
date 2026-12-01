---
id: s02-fix-entry-readmes
status: done
depends_on: [s01-verify-source-issues]
touches:
  - src/*/README.md
  - src/awk/timecards.awk
  - lessons/**
  - plans/es-review-upstream/records/s02-fix-entry-readmes.md
  - plans/es-review-upstream/steps/s02-fix-entry-readmes.md
lane: none
gate: test -s plans/es-review-upstream/records/s02-fix-entry-readmes.md && python3 lessons/book/build.py --check && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "gate command passed (record non-empty, build.py --check ok, git diff --check clean), 2026-11-30. --check-diagrams and sandbox/run.sh src/awk not run (no Mermaid CLI; Docker check denied)."
---
# Fix the confirmed source issues in the entry READMEs

Rows of `plans/es-review-upstream/records/s01-verified.md` for this step: SI-003 to SI-010, SI-012 to SI-018, SI-030.

## Change

- Apply the fix of each row whose verdict is `confirmed` or `confirmed-reworded`. Skip the others.
- Change the smallest piece of text that corrects the claim. Keep the voice of the book (`house-style.md`): short sentences, active voice, no new jargon.
- When a row names two places with the same sentence (an entry README and the lesson page that copies it), change both. Search for the old sentence in the whole repository: `grep -rn "<a few words of the old sentence>" --include=*.md .`.
- `teaches:` in a README front matter must stay equal to the bold **Teaches you:** line (`house-style.md`).
- SI-030 is a comment in `src/awk/timecards.awk` line 37. Change only the comment. Then run `sandbox/run.sh src/awk` if Docker is available, and record the result.
- SI-010 and SI-018 are diagram texts. Change the label and the `accDescr` together and run `python3 lessons/book/build.py --check-diagrams` if the Mermaid CLI is installed.
- After the edits run `python3 lessons/book/build.py --generate`, then `python3 lessons/book/build.py --check`. A change to a README or to a concept source changes generated pages. Commit them with the edit.
- `plans/es-review-upstream/records/s02-fix-entry-readmes.md`: one line for each row: fixed (with the file) or skipped (with the verdict).

## Done when

- Each confirmed row of this step is fixed in every place where the sentence occurs.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
