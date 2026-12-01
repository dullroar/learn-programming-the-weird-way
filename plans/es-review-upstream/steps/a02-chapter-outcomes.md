---
id: a02-chapter-outcomes
status: done
depends_on: [a01-intro-thesis-and-map]
touches:
  - lessons/cs-source/chapters/**
  - lessons/cs/**
  - lessons/languages/**
  - lessons/book/cs.py
  - lessons/book/test_cs.py
  - plans/es-review-upstream/records/a02.md
  - plans/es-review-upstream/steps/a02-chapter-outcomes.md
lane: none
gate: test "$(grep -l 'After this chapter you can' lessons/cs-source/chapters/*.md | wc -l)" -eq 10 && test "$(grep -l 'After this lesson you can' lessons/languages/*.md | wc -l)" -ge 15 && python3 lessons/book/build.py --check && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "gate command (10 chapters, 15 lessons, build.py --check, git diff --check): pass, 2026-11-30"
---
# Give each concept chapter and each language lesson three outcomes

Skip this step if `u03-chapter-outcomes` in `plans/es-review-upstream/records/o01-decisions.md` is `no`.

The study guides tell the reader what they will be able to do ("When you finish, you should be able to"). The 10 concept chapters and the 15 language lessons of the book do not. A course at senior or graduate level needs outcomes that can be examined.

## Change

- In each of the 10 files of `lessons/cs-source/chapters/`, after the opening paragraphs and before the first `##` topic, add a line "**After this chapter you can:**" and exactly three list items. Each item starts with a verb that can be tested (name, trace, predict, classify, compare, explain why). Each item names something that the chapter really teaches. Read the chapter before you write them.
- In each of the 15 lesson files of `lessons/languages/` (not `README.md`), after the opening paragraph, add "**After this lesson you can:**" and three items in the same way. One of the three is about the language. One is about the general idea. One is about the cost or the risk (the step "Do this in production and you're fired").
- Where a matching study guide exists, do not copy its outcomes. The book outcome is about understanding; the guide outcome is about doing the trace.
- At least one outcome in chapter 1 ("Reading an adversarial program"), chapter 5 ("Formal languages as substrates of computation") and chapter 8 ("Abstraction leaks and implementation dependence") names a security skill.
- The bold lead-in is a fixed label. If `lessons/book/cs.py` or its tests list the allowed bold lead-ins, add the two new ones there.
- Regenerate: `python3 lessons/book/build.py --generate`, then `--check`.
- `plans/es-review-upstream/records/a02.md`: the 75 outcomes in one list, for the owner to read.

## Done when

- 10 chapters and 15 lessons have three outcomes each.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
