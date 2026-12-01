# Record of a02-chapter-references

## References found and corrected

| Document | Found | Corrected |
| --- | --- | --- |
| `docs/curriculum.md` | 12 (10 links "Ch N", the "Ch 12, sections 12.11 and 12.12" text, the sentence "the Intro is Ch 1") | 12 |
| `lessons/study-guides/README.md` (column "Book chapters") | 9 links | 0 (the file numbers of concept chapters 1 to 10 are the printed numbers now; SI-041 is closed by step a01) |
| Study guides (`concepts/`, `languages/`) | 0 numbered references | 0 |
| `lessons/*.md`, `lessons/cs-source/**`, `lessons/languages/*.md`, `src/*/README.md` | 0 | 0 |
| `README.md`, `lessons/README.md`, `lessons/intro.md`, `lessons/book/README.md` | ranges and single numbers (1 to 10, 11 to 25, 26 to 29, chapter 9) | 0 (step a01 wrote them; all agree with `--outline`) |
| `lessons/book/VERSIONS.md`, `lessons/book/editorial-audit.md` | "chapter 9", "chapter 10", "chapter 3" | 0 (already the new numbers) |

Changes in the curriculum: Ch 4 to 1, 5 to 2, 6 to 3, 7 to 4, 8 to 5, 9 to 6, 10 to 7, 11 to 8, 13 to 10, and "Ch 12, sections 12.11 and 12.12" to "Ch 9, sections 9.11 and 9.12" (they are the 11th and 12th sections of `cs/09`). The sentence about the Intro now says that the ten concept chapters are Ch 1 to Ch 10 and that the Intro has no number.

`lessons/curriculum/build.py` checked "Ch N" against the order of `chapters.txt`, which counted the Intro and the map pages as chapters. It now uses `printed_numbers()` of `lessons/book/build.py`.

## Table of the guides (`Book chapters` column) as it reads now

| Guide | Book chapters |
| --- | --- |
| Reading adversarial programs | 1 |
| State and control beyond variables | 2, 3, 6 |
| Evaluation, demand and laziness | 4 |
| Formal languages and weird machines | 5 |
| Effects, errors and commitment | 7 |
| Portability, abstraction and cost | 8 |
| Events, callbacks and reactive control | 10 |
| Comparative machine design | 9, patterns |

## Test

`lessons/book/test_chapter_references.py` (3 tests, names contain `chapter_references`). It reads the numbers from `build.printed_numbers()`. It finds each link `[Ch N](x.md)`, `[chapter N](x.md)` or `[N](x.md)` whose target is a chapter file, in README, CONTRIBUTING, TRANSLATING, house-style, `docs/`, `lessons/` and `src/*/README.md`, and fails if N is not the printed number of the target. It found 19 references. A second test proves that it fails on a wrong number (`[Ch 7]` to chapter 4, and the old `[Ch 4]` to concept chapter 1).

The workflow `.github/workflows/pdf-release-gate.yml` is outside `touches`. It needs one added line: `python lessons/book/test_chapter_references.py`.
