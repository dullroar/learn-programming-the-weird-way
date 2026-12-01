---
id: s04-fix-lessons-and-guides
status: done
depends_on: [s03-fix-concepts]
touches:
  - lessons/**
  - docs/curriculum.md
  - plans/es-review-upstream/records/s04-fix-lessons-and-guides.md
  - plans/es-review-upstream/steps/s04-fix-lessons-and-guides.md
lane: none
gate: test -s plans/es-review-upstream/records/s04-fix-lessons-and-guides.md && python3 lessons/book/build.py --check && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "gate (record non-empty, book build --check, git diff --check) passed; study-guides and curriculum build --check passed; 2026-11-30"
---
# Fix the confirmed source issues in the lessons, the study guides and the curriculum

Rows of `plans/es-review-upstream/records/s01-verified.md` for this step: SI-001, SI-002, SI-011, SI-028, SI-029, SI-031 to SI-039.

## Change

- Apply the fix of each row whose verdict is `confirmed` or `confirmed-reworded`. Skip the others.
- Change the smallest piece of text that corrects the claim. Keep the voice of the book (`house-style.md`): short sentences, active voice, no new jargon.
- When a row names two places with the same sentence (an entry README and the lesson page that copies it), change both. Search for the old sentence in the whole repository: `grep -rn "<a few words of the old sentence>" --include=*.md .`.
- `teaches:` in a README front matter must stay equal to the bold **Teaches you:** line (`house-style.md`).
- SI-001 (curriculum, "The commit time proves the order"): say what the commit does prove and what ties the run to it. Suggested: "The commit fixes your prediction before the run. Put the commit id in the run log to tie the two together." The weekly log table already has a row for the commit id.
- SI-034 is a count (16) that does not match its list (15 names). Count the entries from the front matter with `python3 lessons/book/build.py --check` output or `grep -l 'assurance: implementation-permitted' src/*/README.md | wc -l`, and correct the number or the list.
- After a change to a study guide run `python3 lessons/study-guides/build.py --check`. After a change to the curriculum run `python3 lessons/curriculum/build.py --check`.
- After the edits run `python3 lessons/book/build.py --generate`, then `python3 lessons/book/build.py --check`. A change to a README or to a concept source changes generated pages. Commit them with the edit.
- `plans/es-review-upstream/records/s04-fix-lessons-and-guides.md`: one line for each row: fixed (with the file) or skipped (with the verdict).

## Done when

- Each confirmed row of this step is fixed in every place where the sentence occurs.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
