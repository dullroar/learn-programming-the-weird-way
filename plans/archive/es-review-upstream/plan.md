---
gist: "Read me when: you apply to the English book what the Spanish edition and its review of 2026-11-30 found: 39 logged source issues, the stated aims, chapter outcomes, the security strand and graduate track of the curriculum, and the translation guide."
---

# Plan `es-review-upstream`: bring the findings of the Spanish edition into the English book

This file is the high-level plan. The detail is in `steps/`.

## Why

The Spanish edition (`aprende-a-programar-como-un-bicho-raro`) translated every file of this repository at commit `48a4429`. Translation is a slow, close reading. It found 39 places where the English is wrong or imprecise. The translators did not change the English. They logged each place. The log is copied to [`reference/source-issues-from-es.md`](./reference/source-issues-from-es.md).

On 2026-11-30 one model reviewed the whole Spanish edition and its three PDFs against these aims of the owner: a survey of computer science for senior undergraduates and graduate students, taught through old and current programming languages, with emphasis on computer security and on thinking without the usual constraints. Four gaps that the review found belong to the English text, not to the translation:

1. The introduction does not state the three aims. The word "security" is not in `lessons/intro.md`, `lessons/goals.md` or `docs/curriculum.md`. The motto about imagination is in the README and in the goals page only.
2. The introduction does not say that there are three documents, or how to use them together.
3. The book chapters have no outcomes. Only the study guides do.
4. The curriculum says it is also for graduate students and gives them no different work. It asks for no primary source.

## This plan runs before the Spanish plan

The owner wants the English fixed first. The Spanish plan `v4-es-2` has a step (`u01-repin`) that waits for this plan, moves its pin to the merge commit of this plan and translates only the difference. Keep the changes of this plan small and local for that reason: each changed sentence is a sentence to translate again.

## Approach

- **Verify, then fix.** Step `s01` checks every logged issue against the code, a manual or a run. Twelve of the rows came from one model reviewer and nobody checked them. Only a confirmed row is fixed.
- **Fix by family of files**, in three steps, so that each step has one kind of check to run.
- **Add little.** The additions are one paragraph and one small table in the introduction, three outcomes for each chapter and lesson, and two short sections in the curriculum. No chapter is restructured.
- **Keep the link policy.** Wikipedia first. Any other host must be long-lived and free to read and reuse. The owner approves each new host in step `o01`.
- **This repository has no plan tools.** There is no `AGENTS.md`, no index builder and no plan checker here. The step files use the same format as the owner's other repositories. A person or an agent runs the steps in order and runs each `gate` by hand.

## Steps

| Step | Who | Goal | Depends on |
| --- | --- | --- | --- |
| [o01-decisions](./steps/o01-decisions.md) | operator | The owner approves or changes six decisions. | none |
| [s01-verify-source-issues](./steps/s01-verify-source-issues.md) | agent | A verdict with evidence for each of the 39 logged issues. | o01 |
| [s02-fix-entry-readmes](./steps/s02-fix-entry-readmes.md) | agent | Fix the confirmed issues in the entry READMEs (16 rows). | s01 |
| [s03-fix-concepts](./steps/s03-fix-concepts.md) | agent | Fix the confirmed issues in the concept chapters (9 rows). | s02 |
| [s04-fix-lessons-and-guides](./steps/s04-fix-lessons-and-guides.md) | agent | Fix the confirmed issues in the lessons, the guides and the curriculum (14 rows). | s03 |
| [a01-intro-thesis-and-map](./steps/a01-intro-thesis-and-map.md) | agent | The introduction states the three aims and maps the three documents. | s04 |
| [a02-chapter-outcomes](./steps/a02-chapter-outcomes.md) | agent | Three outcomes for each of 10 chapters and 15 lessons. | a01 |
| [a03-curriculum-security-and-graduate](./steps/a03-curriculum-security-and-graduate.md) | agent | A security outcome and strand, and a graduate track with primary sources. | a02 |
| [t01-translating-guide](./steps/t01-translating-guide.md) | agent, light | Add `TRANSLATING.md` and link the Spanish edition. | o01 |
| [k01-untrack-pyc](./steps/k01-untrack-pyc.md) | agent, light | Stop tracking the compiled Python file. | o01 |
| [b01-version-and-rebuild](./steps/b01-version-and-rebuild.md) | agent | Version, rebuild, and the commit for the translators. | a03, t01, k01 |

## Parallelism

- `t01` and `k01` can run at any time after `o01`. They touch files that no other step touches, except `README.md` in `b01`, which runs last.
- `s02`, `s03` and `s04` run in order. Each one regenerates pages that the next one reads.
- `a01`, `a02` and `a03` run in order after `s04`.

## Risks

- **A logged issue is wrong.** Step `s01` exists for this. A row without evidence gets no fix.
- **A fix changes a claim that an exercise tests.** Steps `s02` to `s04` search for every copy of a sentence. Step `b01` runs the exercise verifier for the changed entries.
- **New text is weaker than the book.** The additions are short, and step `a02` gives the owner all 75 outcomes in one record to read before the merge.
- **A primary source has no free copy.** Then the curriculum names the work in text and links the encyclopedia article. It never links a paywalled copy.
- **Fixed phrases are counted by tests.** The acronym sentence must occur once in each publication, and the curriculum has a sentence word limit. Each step runs the `--check` of the document that it changes.
- **The Spanish edition waits.** If this plan is slow, the owner can tell the Spanish plan not to wait (`upstream-first: no` in its `d02` record).
