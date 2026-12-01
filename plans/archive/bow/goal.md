# Goal: bow

## Ralph loop prompt

> You work on plan `bow` in this repository, the English book *Learn Programming the Weird Way!*.
> Read `house-style.md`, then `plans/bow/goal.md` and `plans/bow/plan.md`.
> Open the step file that you were given. Work on the branch that you were given, never on `master`.
> Do only that step. Change only the files in `touches`.
> Read `plans/bow/records/o01-decisions.md` for what the owner decided.
> Run the `gate` command. If it fails, find the cause and correct it. Do not weaken or delete the gate.
> Commit your work. If you cannot finish, write what remains under "Resume notes" in the step file and commit.
> Run an entry only in the sandbox, never on the host. Never write secrets or personal data in any file.

## Goal

The English book and the Spanish edition point to each other, the book has an outline that a reader can follow, and the last known faults of the English text are corrected.

1. **Each edition names the other, in the other language.** The README and the three documents (book, study guides, curriculum) of this repository each have one short paragraph in Spanish, near the front, that points to the same document of the Spanish edition: README to README, book to book, guides to guides, curriculum to curriculum.
2. **The book has a coherent outline.** Today the printed book has 34 chapters in one flat list. Index pages ("By goal", "By language") are numbered as chapters. The concept chapters are files 01 to 10 and print as chapters 4 to 13. The study guides use the file numbers and the curriculum uses the printed numbers, so a reader opens the wrong chapter. After this plan the book has named parts, the index pages are not chapters, the 10 concept chapters print as chapters 1 to 10, and every reference to a chapter number in the three documents agrees with the printed book. A test proves it.
3. **The rubric of the curriculum adds up.**
4. **Seven faults that a cold reader of the Spanish edition found in the English text are corrected** (`reference/source-issues-from-es-2.md`).

The Spanish edition follows with its own plan after this plan merges.

## Done when

- Every step is `done`, the three documents are built again with equal hashes on two builds, a reader has looked at the pages (step `b02`), and the checks of the pull request pass.

## Not in this plan

- New content. A change of a program under `src/`. The locale catalog of the Spanish edition.
