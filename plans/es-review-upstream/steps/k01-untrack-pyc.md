---
id: k01-untrack-pyc
status: done
depends_on: [o01-decisions]
touches:
  - lessons/book/__pycache__/**
  - .gitignore
  - plans/es-review-upstream/steps/k01-untrack-pyc.md
lane: none
gate: test -z "$(git ls-files '*.pyc')" && grep -q '__pycache__' .gitignore && python3 lessons/book/build.py --check && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "gate (no tracked .pyc; __pycache__ in .gitignore; build.py --check; git diff --check) passed 2026-11-30; tree clean after build"
---
# Stop tracking the compiled Python file

`lessons/book/__pycache__/build.cpython-312.pyc` is tracked. Every build rewrites it, so the tree is dirty after a build. The Spanish edition had to write special rules for it.

## Change

- `git rm --cached lessons/book/__pycache__/build.cpython-312.pyc`.
- `.gitignore`: add `__pycache__/` and `*.pyc` if they are not there.

## Done when

- No `.pyc` file is tracked, and a build leaves the tree clean.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
