# Goal: es-review-upstream

## Ralph loop prompt

Use this prompt for each loop iteration. It has no chat history, so keep it complete.

> You work on plan `es-review-upstream` in this repository, the English book *Learn Programming the Weird Way!*.
> Read `house-style.md`, then `plans/es-review-upstream/goal.md` and `plan.md`.
> Open the step file you were given. Work on the branch you were given, never on `master`.
> Do only that step. Change only the files in `touches`.
> Read `plans/es-review-upstream/records/o01-decisions.md` for what the owner approved.
> Run the `gate` command. If it fails, find the cause and fix it. Do not weaken or delete the gate.
> When the gate passes, set `status: done` and write `evidence` (command, result, date). Commit.
> If you cannot finish, keep `status: in_progress`, write what remains under "Resume notes" in the step file, and commit.
> If you are blocked, set `status: blocked` and write the reason. Do not guess.
> Run an entry only in the sandbox (`sandbox/container/run-image.sh`), never on the host.
> Never write secrets or personal data in any file.

## Goal

The English book takes the corrections and the improvements that the Spanish edition and its review of 2026-11-30 found. The 39 logged source issues are each checked and the confirmed ones are fixed. The introduction states the three aims of the book and says how the book, the study guides and the curriculum fit together. Each chapter and lesson has outcomes. The curriculum names its security strand and has a graduate track. The translation guide is in the repository. The three documents are rebuilt.

## Done when

- `plans/es-review-upstream/records/s01-verified.md` has a verdict for all 39 rows, and each confirmed row is fixed.
- `python3 lessons/book/build.py --check`, `python3 lessons/study-guides/build.py --check` and `python3 lessons/curriculum/build.py --check` pass.
- The three PDFs and three EPUBs are rebuilt, and two builds give the same hashes.
- `plans/es-review-upstream/records/b01-rebuild.md` names the commit for the translators.

## Out of scope

- A change to the behavior of an entry program.
- A new entry, a new language or a new chapter.
- Moving the locale catalog of the Spanish edition into this repository (decision U6 leaves it for a later plan).
- Any change in the Spanish repository. Its plan is `plans/v4-es-2/` there.
