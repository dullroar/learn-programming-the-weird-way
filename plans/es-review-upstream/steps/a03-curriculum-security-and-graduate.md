---
id: a03-curriculum-security-and-graduate
status: done
depends_on: [a02-chapter-outcomes]
touches:
  - docs/curriculum.md
  - lessons/curriculum/**
  - lessons/book/test_curriculum.py
  - lessons/book/link-hosts.txt
  - plans/es-review-upstream/records/a03.md
  - plans/es-review-upstream/steps/a03-curriculum-security-and-graduate.md
lane: none
gate: grep -qi 'security' docs/curriculum.md && grep -q 'Graduate track' docs/curriculum.md && python3 lessons/curriculum/build.py --check && python3 lessons/book/build.py --check && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "gate command passed (curriculum and book build --check, git diff --check), 2026-11-30. Links not fetched: no network. See records/a03.md."
---
# Curriculum: name the security strand and add a graduate track with primary sources

Skip the parts that `plans/es-review-upstream/records/o01-decisions.md` turns off (`u04-graduate-track`, `u05-link-hosts`).

The curriculum says it is for senior undergraduates and graduate students. Three gaps:

1. The word "security" is not in `docs/curriculum.md`. The security content is real (weeks 1, 12, 13, 14, 15 and the section "How to think about adversarial programs"), and no outcome names it.
2. Nothing in the work differs for a graduate student.
3. No week asks the student to read a primary source. Every outside link of the book is an encyclopedia page.

## Change in `docs/curriculum.md`

- Section "What you will be able to do": add outcome 7: "Explain how an input format, a pattern or an archive becomes a program when a trusted tool interprets it, and name one defense." Check the tests that count the outcomes (`lessons/book/test_curriculum.py`).
- Add a short section "The security strand" after "How to think about adversarial programs": a table with one row for each week that carries a security idea. Columns: week, idea, where the book covers it. Use only ideas that the book has: threat model and sandbox (week 1), Trojan Source (week 1, exercise F2), regular-expression denial of service and code in a match (week 12), unspecified behavior as attack surface (week 13), language-theoretic security and weird machines (week 14), deserialization and "it is only data" (week 15), capability and authority (week 15). Take the chapter anchors from `lessons/cs/`.
- Add a section "Graduate track" after "How much to do": for each of the five phases, one primary source to read and one written task of one page (relate the source to that phase's entries; say what the source predicted and what it missed). Assessment: the written tasks replace the "Pick one" tier for graduate students, and the capstone must include a comparison with one published design.
- Primary sources: use only hosts that the owner approved in `u05-link-hosts`. The link policy of the book is: Wikipedia first; other hosts must be long-lived and free to read and reuse; no paywalled publisher. Candidate sources, one for each phase: (W) Boucher and Anderson, "Trojan Source: Invisible Vulnerabilities"; (E) Dijkstra, "Go To Statement Considered Harmful" (EWD 215); (I) Hughes, "Why Functional Programming Matters"; (R) Gray, "The Transaction Concept: Virtues and Limitations"; (D) Bratus and others, "Exploit Programming: From Buffer Overflows to Weird Machines and Theory of Computation", or the LangSec page. For each one, find a copy on an approved host. If there is none, link the Wikipedia article about the work or the author and name the paper in text without a link. Never link a paywalled copy.
- Add each approved host to `lessons/book/link-hosts.txt`. Run `python3 lessons/book/build.py --check-links` if the network is available.
- The curriculum has a word limit for a sentence and fixed phase names: run `python3 lessons/curriculum/build.py --check`.
- `plans/es-review-upstream/records/a03.md`: the sources chosen, the host of each, and which ones have no link.

## Done when

- The curriculum names security as an outcome and as a strand, and a graduate student has different work.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
