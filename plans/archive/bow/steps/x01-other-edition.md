---
id: x01-other-edition
status: done
depends_on: [a02-chapter-references]
touches:
  - lessons/**
  - docs/**
  - src/*/README.md
  - README.md
  - CONTRIBUTING.md
  - TRANSLATING.md
  - house-style.md
  - plans/bow/records/**
  - plans/bow/steps/x01-other-edition.md
lane: none
gate: test "$(grep -c 'Prefieres leer en español' README.md)" -eq 1 && grep -q 'bicho-raro#readme' README.md && test "$(grep -rl 'Prefieres leer en español' lessons docs | grep -v '/out/' | wc -l)" -ge 3 && grep -q 'Prefieres leer en español' TRANSLATING.md && test -s plans/bow/records/x01-other-edition.md && python3 lessons/study-guides/build.py --check && python3 lessons/curriculum/build.py --check && python3 lessons/book/build.py --check && ( for t in lessons/book/test_cs.py lessons/book/test_curriculum.py lessons/book/test_diagrams.py lessons/book/test_document_links.py lessons/book/test_editorial.py lessons/book/test_repo_identity.py lessons/book/test_repo_links.py lessons/book/test_study_guides.py; do python3 $t > /dev/null 2>&1 || { echo "FAIL $t"; exit 1; }; done ) && git diff --check
agent: claude
claimed_by: claude sonnet
claimed_at: "2026-12-01T18:41:40Z"
evidence: gate passed 2026-12-01 (driver-verified)
---
# Add one Spanish paragraph that points to the Spanish edition

Decision B4 of `plans/bow/records/o01-decisions.md` has four fixed paragraphs (`b04-readme`, `b04-book`, `b04-guides`, `b04-curriculum`) and their place. Copy each exactly. README points to README, book to book, guides to guides, curriculum to curriculum.

## Change

1. `README.md`: paragraph `b04-readme`, at the place that the decision gives. The README has a sentence "A Spanish edition is at ..." from an earlier plan: remove it if the new paragraph makes it a repeat, or keep one English half-sentence. Do not say the same thing two times.
2. The book, the study guides and the curriculum: paragraphs `b04-book`, `b04-guides`, `b04-curriculum`. Find the source of the first pages of each document (`lessons/front-matter.md`, `lessons/study-guides/front-matter.md`, `lessons/curriculum/front-matter.md` or what the build uses). Put the paragraph where the decision says. It must be in the PDF, the EPUB and the HTML.
3. **Checks that forbid Spanish.** A spelling, language or link check may refuse the paragraph (non-English words, the characters `¿` and `¡`, a new link host or path). The host `github.com/dullroar/` is in `lessons/book/link-hosts.txt`. Allow exactly these four paragraphs, by their text or by a marker, in the narrowest way that the check has. Do not switch a check off for a file.
4. `TRANSLATING.md`: add a short section "The paragraph that points to the other edition". Say: the English source has one paragraph in Spanish near the front of the README and of each document; a translator does not translate it; an edition replaces it with a paragraph in English that points to the same English document (README to README, book to book, guides to guides, curriculum to curriculum); each new edition adds its own pointer paragraph to the English source in its language by a pull request. Quote the opening words "¿Prefieres leer en español?" so that a translator can find it. Add one more short section "The outline": the parts, which sections have no number, and that an edition keeps the same chapter numbers.
5. `plans/bow/records/x01-other-edition.md`: the four places (file and line), each check that you changed and how, and the text of the `TRANSLATING.md` sections.

## Do not change

- Files outside `touches`. The `gate` command. A program under `src/` (only its README).

## Record

The driver sets the status. If you cannot finish, write "Resume notes" below and commit.

## Resume notes

(none)
