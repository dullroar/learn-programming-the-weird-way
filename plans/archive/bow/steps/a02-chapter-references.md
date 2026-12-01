---
id: a02-chapter-references
status: done
depends_on: [a01-outline]
touches:
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - CONTRIBUTING.md
  - TRANSLATING.md
  - house-style.md
  - plans/bow/records/**
  - plans/bow/steps/a02-chapter-references.md
lane: none
gate: test -s plans/bow/records/a02-chapter-references.md && python3 lessons/book/build.py --outline > /dev/null && grep -q 'chapter_references\|chapter-references\|ChapterReferences' lessons/book/test_*.py && python3 lessons/study-guides/build.py --check && python3 lessons/curriculum/build.py --check && python3 lessons/book/build.py --check && ( for t in lessons/book/test_cs.py lessons/book/test_curriculum.py lessons/book/test_diagrams.py lessons/book/test_document_links.py lessons/book/test_editorial.py lessons/book/test_repo_identity.py lessons/book/test_repo_links.py lessons/book/test_study_guides.py; do python3 $t > /dev/null 2>&1 || { echo "FAIL $t"; exit 1; }; done ) && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T18:39:33Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Make every reference to a chapter number agree with the printed book

Step `a01` changed the chapter numbers. `python3 lessons/book/build.py --outline` prints the new numbers.

## Change

1. **Find every reference to a chapter by number** in the three documents and in the repository documents: `docs/curriculum.md` ("Ch 4", "Ch 5" and others, and the sentence that says which numbers it uses), `lessons/study-guides/README.md` (the column "Book chapters": this is source issue SI-041 of `plans/bow/reference/source-issues-from-es-2.md`), each study guide, `lessons/*.md`, `lessons/cs-source/**`, `lessons/languages/*.md`, `src/*/README.md`, `README.md`, `lessons/README.md`, `lessons/book/README.md`. Search for "Ch ", "Chapter ", "chapter ", "chapters " followed by a number, and for section numbers such as "27.3".
2. **Correct each one** to the printed number of its target. The link target tells you which chapter is meant: trust the link, not the old number. Where a text has a number and no link, read the sentence to find the target.
3. **A test that keeps it true.** Add a test (name it so that it contains `chapter_references`) that reads the outline from the build function of step `a01`, finds each "Ch N" or "chapter N" reference that has a link to a chapter file, and fails if N is not the printed number of the linked chapter. Run it over the book sources, the study guides and the curriculum. Prove that it fails on a wrong number (a fixture or a mutation in the test, in the style of the other tests of that file).
4. Regenerate (`python3 lessons/book/build.py --generate`) and run the checks of the study guides and the curriculum.
5. `plans/bow/records/a02-chapter-references.md`: the count of references found and corrected for each document, the table of the guides (`Book chapters` column) as it reads now, and the test.

## Do not change

- Files outside `touches`. The `gate` command. A program under `src/` (only its README).

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
