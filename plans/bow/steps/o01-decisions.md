---
id: o01-decisions
status: done
depends_on: []
touches:
  - plans/bow/records/o01-decisions.md
  - plans/bow/steps/o01-decisions.md
lane: none
gate: grep -Eq '^approved-on: 20[0-9]{2}-[0-9]{2}-[0-9]{2}' plans/bow/records/o01-decisions.md && test "$(grep -c '^b0[0-9]-[a-z-]*: .' plans/bow/records/o01-decisions.md)" -ge 8
agent: operator
claimed_by: operator
claimed_at: "2026-12-01T18:31:14Z"
evidence: gate passed 2026-12-01 (operator step, driver-verified)
---
# Operator: the decisions of the owner

The owner gave the decisions on 2026-12-01. They are in `plans/bow/records/o01-decisions.md`. The driver checks the file.

## Do not change

- Files outside `touches`. The `gate` command. A program under `src/` (only its README).

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
