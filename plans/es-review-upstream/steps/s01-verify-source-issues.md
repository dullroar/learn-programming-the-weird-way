---
id: s01-verify-source-issues
status: done
depends_on: [o01-decisions]
touches:
  - plans/es-review-upstream/records/s01-verified.md
  - plans/es-review-upstream/steps/s01-verify-source-issues.md
lane: none
gate: test "$(grep -c '^| SI-0[0-9][0-9] | ' plans/es-review-upstream/records/s01-verified.md)" -eq 39 && ! grep -q '| undecided |' plans/es-review-upstream/records/s01-verified.md
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T01:46:16Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Check each of the 39 logged source issues against the English text

The Spanish translation found 39 places where the English text looks wrong or imprecise. They are in `plans/es-review-upstream/reference/source-issues-from-es.md` (SI-001 to SI-039). Each row has the file, the line, what the English says, the problem and a suggested fix. The rows are leads. Some are not verified: rows SI-028 to SI-039 came from one model reviewer and no second reader checked them.

## Change

- For each row: open the file at the line. The line numbers are for commit `48a4429`. Search for the quoted text if the line moved.
- Decide one verdict:
  - `confirmed`: the English is wrong or misleading as the row says. Say what evidence you used: the code of the entry, a manual page, a specification, or a run in the sandbox.
  - `confirmed-reworded`: the problem is real, and the suggested fix is not the best one. Write a better fix.
  - `not-a-defect`: the English is correct. Say why.
  - `duplicate`: the same problem as another row (SI-004 and SI-015; SI-005, SI-006 and SI-013; SI-009 and SI-012).
- Four rows have evidence from a run: SI-019, SI-021, SI-022, SI-023. Repeat the run where you can (`sandbox/container/run-image.sh`, or the manual pages `pcre2callout(3)` and `pcre2jit(3)`). If you cannot run it, say so and keep the verdict from reading.
- Do not change any book file in this step.
- `plans/es-review-upstream/records/s01-verified.md`: a table with 39 rows: `| SI-NNN | verdict | evidence | the fix to apply |`.
- If `u01-source-issues` in the decision record lists rows to leave out, give them the verdict `not-a-defect` with the reason "owner decision".

## Done when

- All 39 rows have a verdict.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
