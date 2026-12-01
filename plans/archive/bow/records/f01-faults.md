# f01-faults record

Eight faults of the English text are corrected. Row SI-041 belongs to step a02.

| Id | Verdict | Files changed | What the text says now |
| --- | --- | --- | --- |
| SI-040 | fault, corrected | `docs/curriculum.md` | "the five dimensions marked L, 2 points each, so one entry is worth 10 points". |
| SI-042 | fault, corrected | `lessons/cs-source/chapters/10-events-callbacks-and-reactive-control-flow.md`, `lessons/cs/10-events-callbacks-and-reactive-control-flow.md` (generated) | "a chain of listeners is not a coroutine (see Coroutines)" and "a closure (see Closures and lexical environments) used as a callback". No generator is at fault: the source sentence had the link in place of the noun. |
| SI-043 | fault, corrected | `lessons/study-guides/concepts/formal-languages-and-weird-machines.md`, `lessons/study-guides/concepts/reading-adversarial-programs.md`, `lessons/study-guides/languages/csharp-linq-xaml-and-ports.md` | `ObjectDataProvider` calling the method at load is **guaranteed** (documented by WPF). The use as a program is the stunt. The lesson already said guaranteed. Chapter 8 defines guaranteed as "the specification promises it", so the label fits. |
| SI-044 | fault, corrected | `lessons/study-guides/languages/make-and-cmake.md`, `lessons/study-guides/concepts/state-and-control-beyond-variables.md`, `lessons/study-guides/languages/cobol.md` | The remake of an included makefile and the restart are **guaranteed** (GNU Make manual, "How Makefiles Are Remade"). The use of the restart as a loop is the stunt. "Nobody promised it" is removed. The lesson already said guaranteed. |
| SI-045 | wrong claim, corrected | `lessons/languages/regex.md` (two places), `lessons/problems-overcome.md`, `src/regex-pcre2/timecards.c` (comment only) | The program does not use the JIT, so the interpreter runs every callout in order. The JIT does run callouts, with fewer details in the callout block. The README of the entry was already correct. |
| SI-046 | wrong claim, corrected | `lessons/languages/javascript.md` | A `for` initializer is one declaration or an expression, never both. JavaScript has the comma operator. C# has no comma operator. |
| SI-047 | fault, corrected | `lessons/study-guides/concepts/state-and-control-beyond-variables.md` | "three substrates" in the figure text and "Three different substrates hold the same facts". |
| SI-048 | fault, corrected | `docs/curriculum.md` | Row 1 of the table of questions reads "guide Reading adversarial programs". Every other row already names its guide. |

## Other places that state points or totals

Checked the curriculum, the study guides and the lessons. The weights of the assessment add to 100% (30, 20, 40, 10). The capstone "all seven" dimensions and the peer review dimensions (Evidence, Assurance label, Reproducibility, Safety) agree with the table. No other sum needed a change.

## Other

- The generated files are rebuilt with `python3 lessons/book/build.py --generate`.
- The comment in `src/regex-pcre2/timecards.c` is the one program file that the owner allowed. No code changed. No line number moved.
- No test or lint changed.
