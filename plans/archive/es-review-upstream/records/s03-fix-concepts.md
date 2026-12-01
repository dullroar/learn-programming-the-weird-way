# s03-fix-concepts record

- SI-019: fixed in `lessons/cs-source/chapters/10-events-callbacks-and-reactive-control-flow.md` (CommonJS order, ES module order).
- SI-020: fixed in the same file. A line before the diagram says it is a simplified view without `total-updated`.
- SI-021: fixed in `lessons/cs-source/concepts/compiler-optimization.md` and `src/regex-pcre2/README.md`. The agent could not read the manual pages `pcre2jit(3)` and `pcre2callout(3)` (shell denied). The new text makes no claim about JIT callouts. Open: `lessons/languages/regex.md` lines 61 and 113 repeat the old claim. That file is outside `touches`. A later step must change it.
- SI-022: fixed in `lessons/cs-source/concepts/event-loop.md` (check phase).
- SI-023: fixed in `lessons/cs-source/concepts/monoid-and-fold.md`.
- SI-024: fixed in `lessons/cs-source/concepts/program-counter.md`.
- SI-025: fixed in `lessons/cs-source/concepts/referential-transparency.md`.
- SI-026: fixed in `lessons/cs-source/concepts/scope-and-binding.md`.
- SI-027: skipped (verdict `not-a-defect`).

Generated pages rebuilt: `lessons/cs/03`, `04`, `06`, `08`, `10`.
