# Decisions for the English book (step o01)

The owner fills this file. Each decision has a recommended answer on its `uNN-...:` line.
Change the line if you want another answer. Then write the date on the last line (`approved-on: 2026-12-01`).

## U1. The 39 logged source issues

Recommended: check all 39 and fix each one that step s01 confirms.
To leave rows out, write them after `all-except`, for example `all-except SI-009 SI-012`.

u01-source-issues: all

## U2. State the three aims and the three documents in the introduction

One paragraph and one small table in `lessons/intro.md`, and one sentence in "A word of caution".
The aims: a survey of computer science through old and new languages; reading a program as an adversary would; thinking without the usual constraints.

u02-intro-thesis: yes

## U3. Outcomes for each chapter and lesson

Three outcomes for each of the 10 concept chapters and the 15 language lessons (75 lines of new text, all for you to read in one record before the merge).

u03-chapter-outcomes: yes

## U4. Security strand and graduate track in the curriculum

A seventh outcome about security, a table that shows which week carries which security idea, and a "Graduate track" section: one primary source and one page of writing for each phase.

u04-graduate-track: yes

## U5. New link hosts for primary sources

Your policy: Wikipedia first; other hosts must be long-lived and free to read and reuse; no paywalled publisher.
The graduate track needs primary sources. Step a03 may link only the hosts that you list here. Candidates (the agent must check that each page is free to read before it links it):
`www.cs.utexas.edu` (the Dijkstra archive), `trojansource.codes`, `langsec.org`, `arxiv.org`.
Write `none` to allow no new host. Then each source is named in text and the link goes to its Wikipedia article.

u05-link-hosts: www.cs.utexas.edu trojansource.codes langsec.org arxiv.org

## U6. The translation guide, and the locale catalog

The patch `reference/translating-guide.patch` adds `TRANSLATING.md`. The guide's own banner asked for your sign-off. Read it before you answer `yes`.
The Spanish edition also built a locale catalog (`lessons/book/locale/`) that takes every generated English string out of the build scripts. Moving it into this repository is a larger change and is not in this plan.

u06-translating-guide: yes

## Approval

approved-on: 2026-11-30
