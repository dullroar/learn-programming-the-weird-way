# Record of b02-page-check

The reader looked at the printed pages. The reader fixed nothing. Renders and text layers were made in a scratch folder outside the repository.

## Pages looked at

| PDF | Pages | What |
| --- | --- | --- |
| Book (392 pages) | 1 to 4, 24, 25, 35, 42, 60, 75, 95, 111, 131, 149, 158, 175, 188, 189, 191, 223, 263, 315, 316, 327, 337, 344, 345, 366, 383 | Front matter, contents, part pages, chapter openers (as images or text) |
| Book | 20, 52, 90, 120, 140, 170, 195, 245, 296, 330, 340, 360 | Damage sample of body pages (images) |
| Study guides (224 pages) | 1 to 4, 13, 16, 30, 55, 75, 100, 170, 190, 215 | Front matter, table "Book chapters", damage sample of 8 body pages |
| Curriculum (12 pages) | 1 to 12 | All pages as images |

Also checked: all 524 bookmarks of the book, 267 of the guides and 18 of the curriculum point to a page that holds the heading text (0 misses). All 622 contents links on book pages 4 to 11 land on the matching heading.

## 1. Outline of the book (decision B1)

The PDF has no running head, only the page number. The check at the headings uses the heading text.

| Item | Printed | Page | Result |
| --- | --- | --- | --- |
| Introduction | "Intro: why these lessons exist", no number | 12 | pass |
| Map "By goal" | no number, after the introduction | 18 | pass |
| Part I: Concepts | own page | 24 | pass |
| Map "By computer science concept" | no number, opens Part I | 25 | pass |
| Chapters 1 to 10 | 1 How to read an adversarial program (35), 2 What counts as a machine? (42), 3 Control flow and continuations (60), 4 Evaluation and demand (75), 5 Formal languages as computational substrates (95), 6 State beyond variables (111), 7 Effects, errors and commitment (131), 8 Abstraction leaks and implementation dependence (149), 9 Comparative case studies (158), 10 Events, callbacks and reactive control flow (175) | as listed | pass. Order and number equal source files 01 to 10 |
| Part II: Languages | own page | 188 | pass |
| Map "By language" | no number, opens Part II | 189 | pass |
| Chapters 11 to 25 | 11 APL (191), 12 AWK, 13 C#, LINQ and XAML, 14 COBOL (223), 15 ed and Ex, 16 Common Lisp, 17 find, 18 Forth, 19 Haskell, 20 JavaScript (263), 21 m4, 22 GNU Make and CMake, 23 Regular expressions, 24 tar, 25 Tcl (307) | 191 to 307 | pass. 15 lessons, present order |
| Part III: Patterns and problems | own page | 315 | pass |
| Map "By solution pattern" | no number, opens Part III | 316 | pass |
| Chapters 26, 27 | 26 Problems overcome, 27 Blocking problems | 327, 337 | pass. Sections follow (27.3 on page 339) |
| Part IV: Practice | own page | 344 | pass |
| Chapters 28, 29 | 28 Exercises, 29 Answer key | 345, 366 | pass. Sections 28.x and 29.x follow |
| Back index | "Index", no number, after chapter 29 (a01 recorded it as a difference) | 383 | pass |

Section numbers inside chapters follow the chapter (1.1 to 1.8, 2.1 to 2.12, 3.1 to 3.9 ... 10.1 to 10.13, 11.x to 29.x). The contents and the bookmarks agree. The bookmarks show the part titles at the same level as the chapters (a flat list), as a01 recorded. Chapter openers opened and compared with the contents: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 20, 26, 27, 28, 29 (17). All match.

## 2. Chapter references

Count: 38 references checked. The reference is correct when the number is the printed number of the chapter that the text means.

| Where | Reference | Means | Correct |
| --- | --- | --- | --- |
| Book p16 to 17 (Intro) | "Part I ... chapters 1 to 10", "chapters 11 to 25", "chapters 26 and 27", "chapters 28 and 29" (4) | the four parts | yes (4) |
| Curriculum p8, week 1 | Ch 1 | How to read an adversarial program (link `cs/01`) | yes |
| Curriculum, week 2 | Ch 2 | What counts as a machine? (`cs/02`) | yes |
| Curriculum, week 3 | Ch 3 | Control flow and continuations (`cs/03`) | yes |
| Curriculum, week 5 | Ch 6 | State beyond variables (`cs/06`) | yes |
| Curriculum, week 7 | Ch 4 | Evaluation and demand (`cs/04`) | yes |
| Curriculum, week 10 | Ch 10 | Events, callbacks and reactive control flow (`cs/10`) | yes |
| Curriculum, week 11 | Ch 7 | Effects, errors and commitment (`cs/07`) | yes |
| Curriculum, week 13 | Ch 8 | Abstraction leaks (`cs/08`) | yes |
| Curriculum, week 14 | Ch 5 | Formal languages (`cs/05`) | yes |
| Curriculum, week 15 | Ch 9, sections 9.11 and 9.12 | "Where does the program live..." and "Writing a program down..." are 9.11 and 9.12 in the contents | yes (2) |
| Curriculum p7 to 8 | "The ten concept chapters are Ch 1 to Ch 10. The Intro and the index pages have no number." | Part I | yes |
| Guides p13, row 1 | 1 | Reading adversarial programs = chapter 1 | yes |
| Guides, row 2 | 2, 3, 6 | State and control: What counts as a machine?, Control flow, State beyond variables | yes (3) |
| Guides, row 3 | 4 | Evaluation and demand | yes |
| Guides, row 4 | 5 | Formal languages | yes |
| Guides, row 5 | 7 | Effects, errors and commitment | yes |
| Guides, row 6 | 8 | Abstraction leaks (guide: portability, abstraction and cost) | yes |
| Guides, row 7 | 10 | Events, callbacks | yes |
| Guides, row 8 | 9, patterns | Comparative case studies; "patterns" is the unnumbered map "By solution pattern" (link `patterns.md`) | yes (2) |
| Book p35 and following | section numbers inside chapters (3.2 inside 3, 27.3 inside 27) | own chapter | yes |

Every link target of a numbered reference is the matching source file `lessons/cs/NN-...md` (read with `pymupdf`). The links go to the GitHub source page, not to a page of the PDF. The 9 table rows of the guides: 8 rows, 14 numbers, all correct.

Stale numbers: a search of the three text layers for `Ch N`, `chapter N`, `chapters N` and old versions (`v3`, `v4`, `v5`) found no old-style number. The curriculum names the adversarial chapter as Ch 1. The Intro names chapters by range only.

## 3. Spanish paragraph (decision B4)

| PDF | Count | Page | Place | Formatting | Link target | Result |
| --- | --- | --- | --- | --- | --- | --- |
| Book | 1 | 3 | After the copyright page, before the contents (page 4) | Bold question, italic title, link, no raw marks | book PDF `.../blob/HEAD/aprende-a-programar-como-un-bicho-raro.pdf` | pass |
| Study guides | 1 | 3 | After the copyright page, before the contents | Same | guides PDF `...-guias-de-estudio.pdf` | pass |
| Curriculum | 1 | 2 | After the title page (it holds the copyright line), before the contents (page 3) | Same | `.../blob/HEAD/programa-del-curso.pdf` | pass |
| `README.md` | 1 | line 6 | Directly after the "40 challenges in 29 languages" line and its comment, before the first paragraph | `**¿Prefieres leer en español?**` and `*¡Aprende a programar como un bicho raro!*`, link `[README](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro#readme)` | Spanish README | pass |

Fonts: the bold part is `DejaVu-Serif-Bold`, the title is `DejaVu-Serif-Oblique`. The characters `¿`, `¡`, `ñ` and accents print correctly. The search for `**`, `](` in the text layers found nothing in the paragraphs. Each text is the exact text of decision B4. Each paragraph sits alone on its own page (a mostly empty page).

## 4. Rubric of the curriculum

| Check | Result |
| --- | --- |
| Table marks L for: Trace and prediction, Evidence, Assurance label, Mechanism, Safety (5 rows) | 5 |
| Text: "the five dimensions marked L, 2 points each, so one entry is worth 10 points" | agrees (5 x 2 = 10) |
| Text: "Score every dimension from 0 to 2" | agrees with 2 points each |
| Capstone "uses all seven": 7 rows all carry C | agrees |
| Peer review: rows marked P are Evidence, Assurance label, Reproducibility, Safety (4), as the text of the exercises names them | agrees |
| Assessment weights 30, 20, 40, 10 | 100% |

Result: pass.

## 5. The eight corrected source issues

| Id | Where printed | What it says now | Result |
| --- | --- | --- | --- |
| SI-040 | Curriculum p12 | "The prediction log uses the five dimensions marked L, 2 points each, so one entry is worth 10 points." | pass |
| SI-042 | Book p178 to 179 (10.5) | "so a chain of listeners is not a coroutine (see Coroutines)" and "a closure (see Closures and lexical environments) used as a callback: it keeps variables, but not a place to resume." | pass |
| SI-043 | Guides p33 (3.8), p186 (state/formal rows), p16-ish reading guide, book 13.3 | `ObjectDataProvider` runs methods at parse: label "guaranteed", "WPF documents this behavior. The stunt is the use". The book tag: "ObjectDataProvider calling methods on construction is guaranteed by WPF's documentation". The document-order and carrier-array claims are a different behavior, labeled accidentally exploited | pass, one label for the behavior in all 5 places |
| SI-044 | Book 22.1 tag, guides 7.8 (p77 to 78), guides p186 area ("Make re-executes itself ... guaranteed") | Remake and restart: "guaranteed"; "The stunt is the use of the restart as a loop." Another row labels the use as a loop "accidentally exploited" (see finding F1) | pass with note |
| SI-045 | Book 23.3, 23.9, 27.3.5, pattern table | "and it does not use the JIT. It uses the interpreter, which runs every callout in order." "The JIT runs callouts, but with fewer details in the callout block." No "JIT does not support callouts" is left | pass |
| SI-046 | Book 20.5 area (JavaScript, "Quirks") | "A for initializer is one declaration or an expression, never both ... JavaScript has the comma operator ... C# has no comma operator: its initializer is a declaration or a list of statements." | pass |
| SI-047 | Guides 16.5 (p170) | "here is the same machine in three substrates" and "Three different substrates hold the same facts" (the table has three columns) | pass |
| SI-048 | Curriculum p8, week 1 | "Ch 1, guide Reading adversarial programs" | pass |

## 6. Version

| Place | Text | Result |
| --- | --- | --- |
| Book title page and copyright page | "Learn Programming the Weird Way! v6" | v6 |
| Guides title page | "A companion to Learn Programming the Weird Way! v6." | v6 |
| Guides copyright page | "Study Guides (companion to v6)" | v6 |
| Curriculum title page | "A companion to Learn Programming the Weird Way! v6 and its study guides." | v6 |
| Bookmark of the book | "Learn Programming the Weird Way! v6" | v6 |

No `v3`, `v4` or `v5` in the three text layers.

## 7. Damage sample

12 body pages of the book (20, 52, 90, 120, 140, 170, 195, 245, 296, 330, 340, 360): headings at the right level, wide tables inside the margins, diagram (page 120) whole, listings whole, links blue. No damage. 8 body pages of the guides (16, 30, 55, 75, 100, 170, 190, 215): same, including the figure on page 170 and the wide tables. All 12 pages of the curriculum: figure 1 whole, tables whole, rubric table whole. No lost text found. Two small items: the label of the box in the curriculum figure (p5) and in the guides figure (p170, "Invariant I holds for s and for s'") touch the top border of the box (low).

## Findings

| # | PDF | Page | Exact text | Severity |
| --- | --- | --- | --- | --- |
| F1 | Book; guides | book 22.1 "Tags"; guides 7.8 (p78) and the comparative guide table (p186 area) | "remaking included makefiles and restarting are guaranteed by the GNU Make manual but its use as a loop is accidentally exploited"; table row "Using that restart as a loop ... accidentally exploited" with "Nobody promised it for counting cards". Book 8.5 says "it never promised that you could use that as a loop". The behavior has one label (guaranteed); the use has another. This follows B3 ("the use is the stunt") but a student may read two labels for one mechanism | low |
| F2 | Guides | 11 and following | The guides number their own chapters 1 to 22 ("2 Reading adversarial programs study guide"). Book chapter 2 is "What counts as a machine?". The column "Book chapters" makes the difference clear, but a reader may mix the two | low |
| F3 | Book; guides | 3 (book), 3 (guides), 2 (curriculum) | The pointer paragraph is alone on an otherwise empty page | low |
| F4 | Book | 25 | "By solution patterns follows the mechanisms" but the map is titled "By solution pattern" | low |
| F5 | Curriculum; guides | curriculum 5; guides 170 | Figure box label touches the box border | low |
| F6 | Book | bookmarks | Part titles are at the same bookmark level as the chapters, not parents (a01 recorded it) | low |
| F7 | Curriculum; guides | 8, 13 | Chapter numbers link to the GitHub source file, not to a page of the PDF | low |

No high finding. No medium finding.

result: pass
