---
id: a01-intro-thesis-and-map
status: done
depends_on: [s04-fix-lessons-and-guides]
touches:
  - lessons/intro.md
  - lessons/README.md
  - lessons/goals.md
  - plans/es-review-upstream/records/a01.md
  - plans/es-review-upstream/steps/a01-intro-thesis-and-map.md
lane: none
gate: grep -qi 'security' lessons/intro.md && grep -q 'study-guides' lessons/intro.md && grep -q 'curriculum' lessons/intro.md && grep -q 'NO BLOCKERS' lessons/intro.md && python3 lessons/book/build.py --check && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "gate command passed (grep checks, build.py --check, git diff --check); editorial tests 6 passed; 2026-11-30"
---
# State the three aims in the introduction, and say how the three documents fit together

Skip this step (set `status: done`, evidence "skipped by owner") if `u02-intro-thesis` in `plans/es-review-upstream/records/o01-decisions.md` is `no`.

A review of the Spanish edition found two gaps in the opening of the book. They are gaps of the English text.

1. **The aims are not stated where a reader starts.** The book has three aims: a survey of computer science through old and new languages, the habit of reading a program as an adversary would (security), and thinking without the usual constraints. The security aim first appears in the chapter "Reading an adversarial program". The motto "THERE ARE NO BLOCKERS, JUST NOT ENOUGH IMAGINATION" is in `README.md` and in `lessons/goals.md`, and not in `lessons/intro.md`. The word "security" is not in `lessons/intro.md` or `lessons/goals.md`.
2. **The introduction does not say that there are three documents.** `lessons/intro.md` does not mention the study guides or the curriculum. A reader of the book PDF learns about them only in the index.

## Change

- `lessons/intro.md`: after the paragraph "The stunts are the door. These lessons are what is behind it.", add one short paragraph (3 to 5 sentences) that states the three aims in plain words and ends with the motto. Write for a senior undergraduate or a graduate student. Do not promise more than the book has.
- `lessons/intro.md`, section "Three ways in": add a short subsection "Three documents" (a 3-row table): the book (read it: the ideas, the lessons, the exercises), the study guides (work through them: one fixed trace, predictions and evidence questions for each language family and concept), the curriculum (follow it: 16 weeks that put the first two in order). Link each with the same link form that `lessons/index.md` uses for the study guides.
- `lessons/intro.md`, section "A word of caution": add one sentence that says why the caution is also a lesson: these programs do on purpose what an attacker does by surprise, and the chapter "Reading an adversarial program" teaches how to read them.
- Keep the house style: no heading numbers, sentence case, short sentences.
- Run `python3 lessons/book/build.py --check`. The editorial tests count some fixed phrases (the acronym sentence must occur once in each publication): `python3 -m pytest lessons/book/test_editorial.py` or `python3 lessons/book/test_editorial.py`.
- `plans/es-review-upstream/records/a01.md`: the three added pieces of text.

## Done when

- A reader of the first two pages knows the three aims and the three documents.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
