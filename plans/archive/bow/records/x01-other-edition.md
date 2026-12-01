# Record of x01-other-edition

## The four places

| Paragraph | File | Place |
| --- | --- | --- |
| `b04-readme` | `README.md` line 6 | Directly after the comment under "40 challenges in 29 languages", before the first paragraph. |
| `b04-book` | `lessons/front-matter.md`, last `<section class="otheredition">` | After the copyright page, before the contents. |
| `b04-guides` | `lessons/study-guides/front-matter.md`, last `<section class="otheredition">` | After the copyright page, before the contents. |
| `b04-curriculum` | `lessons/curriculum/front-matter.md`, last `<section class="otheredition">` | After the title page, before the contents. |

Each document inserts its front matter before the contents, so the paragraph is in the PDF, the EPUB and the HTML. The old English sentence "A Spanish edition is at ..." in `README.md` is removed, because the new paragraph says the same thing. The new section has its own page style in `lessons/book/book.css` (`.otheredition`).

## Checks that I changed

None. No spelling, language or link check refused the four paragraphs. The host `github.com/dullroar/` was already in `lessons/book/link-hosts.txt`.

## Text of the `TRANSLATING.md` sections

Section "The paragraph that points to the other edition": the English source has one paragraph in Spanish near the front of the README and of each document. It starts with "¿Prefieres leer en español?". A translator does not translate it. An edition replaces it with a paragraph in English that points to the same English document (README to README, book to book, guides to guides, curriculum to curriculum). Each new edition adds its own pointer paragraph, in its own language, by a pull request.

Section "The outline": four parts (Concepts, Languages, Patterns and problems, Practice); a part title has no number; the introduction, the four index pages and the back index have no number; the 10 concept chapters print as chapters 1 to 10; an edition keeps the same chapter numbers.
