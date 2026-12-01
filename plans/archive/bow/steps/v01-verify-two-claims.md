---
id: v01-verify-two-claims
status: done
depends_on: [o01-decisions]
touches:
  - plans/bow/records/v01-verified.md
  - plans/bow/steps/v01-verify-two-claims.md
lane: none
gate: test -s plans/bow/records/v01-verified.md && grep -Eq '^si-045: (correct|wrong)' plans/bow/records/v01-verified.md && grep -Eq '^si-046: (correct|wrong)' plans/bow/records/v01-verified.md
agent: operator
claimed_by: operator
claimed_at: "2026-12-01T18:31:15Z"
evidence: gate passed 2026-12-01 (operator step, driver-verified)
---
# Operator: check two technical claims against the documentation

Two rows of `plans/bow/reference/source-issues-from-es-2.md` need a source that the loop agents cannot reach.

- **SI-045**: "PCRE2 JIT does not support callouts" (`lessons/languages/regex.md`). Check the PCRE2 documentation (`pcre2jit`, `pcre2callout`).
- **SI-046**: "The comma has two meanings. ... C# lets you mix the two in an initializer. JavaScript does not." (`lessons/languages/javascript.md`). Check the C# language specification (the `for` statement, `for_initializer`) and the ECMAScript specification (the comma operator, `for` declarations).

The plan manager starts a session with network access. It writes `plans/bow/records/v01-verified.md` with, for each row: the line `si-045: correct|wrong` or `si-046: correct|wrong` (is the sentence of the book correct?), the name of the document and the section that it read, a short quote, and the corrected sentence for the book if the claim is wrong.

## Do not change

- Files outside `touches`. The `gate` command. A program under `src/` (only its README).

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
