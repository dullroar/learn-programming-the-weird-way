---
id: f01-faults
status: done
depends_on: [v01-verify-two-claims]
touches:
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - CONTRIBUTING.md
  - TRANSLATING.md
  - house-style.md
  - plans/bow/records/**
  - plans/bow/steps/f01-faults.md
  - src/regex-pcre2/timecards.c
lane: none
gate: test -s plans/bow/records/f01-faults.md && test "$(grep -c '^| SI-04[0-8] | ' plans/bow/records/f01-faults.md)" -eq 8 && grep -q 'five dimensions' docs/curriculum.md && ! grep -q 'four dimensions marked L' docs/curriculum.md && ! grep -rq 'three substances\|Three different substances' lessons/study-guides lessons/cs-source && python3 lessons/book/build.py --check && ( for t in lessons/book/test_cs.py lessons/book/test_curriculum.py lessons/book/test_diagrams.py lessons/book/test_document_links.py lessons/book/test_editorial.py lessons/book/test_repo_identity.py lessons/book/test_repo_links.py lessons/book/test_study_guides.py; do python3 $t > /dev/null 2>&1 || { echo "FAIL $t"; exit 1; }; done ) && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T18:33:55Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Correct the rubric arithmetic and the seven faults

Read `plans/bow/reference/source-issues-from-es-2.md` (nine rows) and `plans/bow/records/o01-decisions.md`. This step corrects eight rows. Row SI-041 (the chapter numbers in the guides) belongs to step `a02`.

Check each row in the English files first. The line numbers can be off by some lines.

## Change

- **SI-040, the rubric** (`docs/curriculum.md`): decision `b02-rubric`. Write "the five dimensions marked L" and "10 points". Then read the whole rubric and every other place that states points, weights or totals (the curriculum, the study guides, the lessons): each sum must agree with the table. Correct each one that does not, and list them in the record.
- **SI-042**: a section title is pasted into a sentence ("a Closures and lexical environments used as a callback", "is not a Coroutines"). Find every such sentence in `lessons/cs-source/` (search for an article followed by a link or a title in title case). Write the plain noun and name the section after it, for example "a closure (see Closures and lexical environments)". If a generator builds the sentence, correct the generator or its data.
- **SI-043 and SI-044**: decision `b03-labels`. Read the definition of the three assurance labels first. Use one label for each behavior in the lesson, the study guides and every other place. Where a text called the use "accidentally exploited" or "nobody promised it", say what is true: the behavior is documented, and the use is one that the documentation does not show.
- **SI-045 and SI-046**: read `plans/bow/records/v01-verified.md`. If a claim is `wrong`, write the corrected sentence of that record in every place that has the claim (lesson, entry README, study guides). If it is `correct`, leave the text and say so.
- **SI-047**: "substances" becomes "substrates" in the study guides (the three-substrate figure and its text).
- **SI-048**: in the table of questions of `docs/curriculum.md`, column "Reading", each row names its guide (for example "guide Reading adversarial programs"), not the bare word "guide".
- Regenerate what the build generates (`python3 lessons/book/build.py --generate`), and run the study-guide and curriculum checks (`python3 lessons/study-guides/build.py --check`, `python3 lessons/curriculum/build.py --check`).
- `plans/bow/records/f01-faults.md`: one table row for each of SI-040, SI-042 to SI-048, in the form `| SI-0NN | verdict | files changed | what the text says now |`.

## Notes from the plan manager (2026-12-01)

- `plans/bow/records/v01-verified.md` says that both claims are wrong, and it has the corrected sentences. Use them.
- One more place has the wrong claim: the comment in `src/regex-pcre2/timecards.c` near line 83, "(No JIT: PCRE2's JIT does not support callouts.)". The owner allows this one change of a program file: replace only that comment with "(No JIT: the interpreter is used, and it runs every callout in order.)". Change no code. If a listing of that line is printed in a lesson, a README or a guide, the build takes it from the file: regenerate.

## Do not change

- Files outside `touches`. The `gate` command. A program under `src/` (only its README).

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
