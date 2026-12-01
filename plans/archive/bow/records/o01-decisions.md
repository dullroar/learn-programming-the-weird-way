# Decisions for plan bow (step o01)

The owner gave these decisions on 2026-12-01. The agents read the `bNN-...:` lines.

## B1. The outline of the book

- The introduction is front matter. It has no chapter number.
- The four index pages ("By goal", "By computer science concept", "By language", "By solution pattern") are maps. They have no chapter number. "By computer science concept" opens Part I. "By language" opens Part II. "By solution pattern" opens Part III. "By goal" stays near the front, after the introduction, as a map of the whole book.
- Part I, Concepts: the 10 concept chapters, in the order of their source files `01` to `10`, print as chapters 1 to 10. The printed number equals the file number.
- Part II, Languages: the 15 language lessons print as chapters 11 to 25, in the present order.
- Part III, Patterns and problems: "Problems overcome" and "Blocking problems" print as chapters 26 and 27.
- Part IV, Practice: "Exercises" and "Answer key" print as chapters 28 and 29.
- If the build cannot print a part or an unnumbered map in exactly this form, keep the two rules that matter and record the difference: (1) concept chapter N prints as chapter N; (2) a map is not a numbered chapter.

b01-outline: parts I to IV; concept chapters 1 to 10; languages 11 to 25; maps and introduction not numbered

## B2. The rubric

The table of the rubric marks five dimensions with L (the prediction log). The text says four dimensions and 8 points. The table is right.

b02-rubric: five dimensions marked L, 2 points each, 10 points for one entry

## B3. One assurance label for one behavior

- `ObjectDataProvider` calls the named method when the XAML loads. That is documented behavior. The label is **guaranteed**. The stunt is the use: the documentation does not show it as a loop.
- GNU Make remakes an included makefile and then restarts. That is documented behavior ("How Makefiles Are Remade"). The label is **guaranteed**. The stunt is the use of the restart as a loop.
- Before you apply these, read how chapter 8 (file `08`) defines the three labels. If its definition makes another label correct, use the definition, apply one label in every place, and write the reason in the record.

b03-labels: ObjectDataProvider guaranteed; Make remake and restart guaranteed; the use is the stunt

## B4. The paragraph that points to the Spanish edition

Copy each paragraph exactly, with its marks. Place: in `README.md`, directly after the line with "40 challenges in 29 languages" and its comment, before the first paragraph. In each document: on the first page of text after the title page and the copyright page, before the contents if the build allows it, else as the first paragraph of the first section.

b04-readme: **¿Prefieres leer en español?** Este proyecto tiene una edición en español, *¡Aprende a programar como un bicho raro!* Empieza por su [README](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro#readme).
b04-book: **¿Prefieres leer en español?** Este libro tiene una edición en español: [*¡Aprende a programar como un bicho raro!*](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/blob/HEAD/aprende-a-programar-como-un-bicho-raro.pdf)
b04-guides: **¿Prefieres leer en español?** Estas guías de estudio tienen una edición en español: [*¡Aprende a programar como un bicho raro! Guías de estudio*](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/blob/HEAD/aprende-a-programar-como-un-bicho-raro-guias-de-estudio.pdf)
b04-curriculum: **¿Prefieres leer en español?** Este programa del curso tiene una edición en español: [*Programa del curso*](https://github.com/dullroar/aprende-a-programar-como-un-bicho-raro/blob/HEAD/programa-del-curso.pdf)

## B5. The version

The outline changes every chapter number. That is a new version of the book.

b05-version: 6

## Approval

approved-on: 2026-12-01
