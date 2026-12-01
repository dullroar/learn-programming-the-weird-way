---
id: t01-translating-guide
status: done
depends_on: [o01-decisions]
touches:
  - TRANSLATING.md
  - CONTRIBUTING.md
  - README.md
  - plans/es-review-upstream/records/t01.md
  - plans/es-review-upstream/steps/t01-translating-guide.md
lane: none
gate: test -s TRANSLATING.md && grep -q 'TRANSLATING.md' CONTRIBUTING.md && grep -q 'aprende-a-programar-como-un-bicho-raro' README.md && python3 lessons/book/build.py --check && git diff --check
agent: claude
tier: light
claimed_by: ""
claimed_at: ""
evidence: "gate command (test -s TRANSLATING.md, grep CONTRIBUTING and README, build.py --check, git diff --check) passed on 2026-11-30"
---
# Add the translation guide and link the Spanish edition

Skip the guide (and do only the README link) if `u06-translating-guide` in `plans/es-review-upstream/records/o01-decisions.md` is `no`.

The Spanish edition wrote a guide on how to translate a technical project with several language models. A patch for this repository is ready: `plans/es-review-upstream/reference/translating-guide.patch`. It adds `TRANSLATING.md` and one sentence to `CONTRIBUTING.md`. It applies to commit `48a4429`.

## Change

- `git apply plans/es-review-upstream/reference/translating-guide.patch`. If it does not apply, apply the two changes by hand from the patch text.
- The patch links the Spanish version at `.../blob/main/TRADUCTORIO.md`. The default branch of the Spanish repository is `loop/es-v4`, and its plan `v4-es-2` can move the file to `translation/TRADUCTORIO.md`. Link the repository page and name the file in text, so that the link does not break: `[Versión en español](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro) (file TRADUCTORIO.md)`.
- Add three lessons that the review of 2026-11-30 gave, as a short section "What a review found afterwards" at the end of `TRANSLATING.md`:
  1. A segment-by-segment translation is exact and still reads as a translation. Plan one editing pass for voice after the translation, with a native reader at the end.
  2. Decide early what stays in the source language (file names, data values such as category words, markers, link targets). The Spanish edition changed these decisions midway and ended with two languages for the same value.
  3. Write deterministic checks for things that a reader sees first: the title page, the names of recurring headings, the links of the README, and generated blocks in the wrong language.
- `README.md`: add one line near the link to the book: "A Spanish edition is at [aprende-a-programar-como-un-bicho-raro](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro)."
- `plans/es-review-upstream/records/t01.md`: what was applied.

## Done when

- The guide is in the repository and the README links the Spanish edition.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
