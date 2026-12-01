# Record of a01-outline

mechanism: Pandoc's `--number-sections` numbers every top-level heading in the order of `chapters.txt`, so `build.py` now adds the class `unnumbered` to the headings of the files in `UNNUMBERED` and inserts one unnumbered part heading before the file that opens each part (`PARTS`), in the Pandoc JSON before any writer runs (HTML, EPUB and PDF share it).

concept-chapter-1-prints-as: 1

## Output of `python3 lessons/book/build.py --outline`

Format: part | number | title | source file.

```
front and back | no number | Intro: why these lessons exist | lessons/intro.md
front and back | no number | By goal | lessons/goals.md
Part I: Concepts | no number | By computer science concept | lessons/cs/README.md
Part I: Concepts | 1 | How to read an adversarial program | lessons/cs/01-reading-an-adversarial-program.md
Part I: Concepts | 2 to 10 | (concept chapters 02 to 10, number equals file number)
Part II: Languages | no number | By language | lessons/languages/README.md
Part II: Languages | 11 to 25 | APL (11) to Tcl (25)
Part III: Patterns and problems | no number | By solution pattern | lessons/patterns.md
Part III: Patterns and problems | 26 | Problems overcome | lessons/problems-overcome.md
Part III: Patterns and problems | 27 | Blocking problems | lessons/blocking-problems.md
Part IV: Practice | 28 | Exercises | lessons/exercises.md
Part IV: Practice | 29 | Answer key | lessons/answers-key.md
front and back | no number | Index | lessons/index.md
```

(Rows 2 to 10, 11 to 25 are shortened here. The command prints every file.)

## Files changed

- `lessons/book/build.py`: `PARTS`, `MAPS`, `UNNUMBERED`, `part_titles()`, `printed_numbers()`, `outline()`, `--outline`, `part_heading()`, and the marking in `prepare_document`.
- `lessons/book/book.css`: style of `h1.part`.
- `lessons/book/test_outline.py`: new tests.
- `lessons/book/README.md`, `lessons/README.md`, `lessons/intro.md`, `README.md`: text that describes the outline.

## Tests

`lessons/book/test_outline.py` (6 tests): concept chapter N prints as N; no map, no introduction and no back index has a number; numbers 1 to 29 have no gap; the parts are in order; the HTML has `<h1 data-number="N">` for 1 to 29 and each part title (this test is skipped if `out/weird-way.html` is absent).

The workflow `.github/workflows/pdf-release-gate.yml` lists test files one by one (it has `python lessons/book/test_editorial.py`). It is outside `touches`. It needs one added line: `python lessons/book/test_outline.py`. Someone must add it.

## HTML check

I read the `<h1>` list of `lessons/book/out/weird-way.html` after `--check`. The contents list and the text show parts I to IV, unnumbered maps and introduction, chapters 1 to 29. Section 27.3 ("Per-approach walls") follows the new number. The PDF and EPUB were not built (not required in this step); they use the same document.

## Differences from the decision

- "Index" (the generated back index, `index.md`) is not in the decision. It printed as chapter 35 before. It now has no number and belongs to no part, because a chapter 30 outside the decision would break "numbers end at 29".
- Part titles are unnumbered top-level headings, so in the contents they appear at the same level as the chapters (flat list), not as a parent level. The part title is visible in the contents and in the text. In the PDF the part heading has its own page (CSS `h1.part`); not checked visually here.
- The text of other chapters still has old chapter numbers in running text. Step `a02` changes them.
- The study guides and the curriculum are not changed here (`lessons/curriculum/build.py` still counts from the order of `chapters.txt`; step `a02`).
