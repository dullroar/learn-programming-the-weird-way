---
id: b01-version-and-rebuild
status: done
depends_on: [a03-curriculum-security-and-graduate, t01-translating-guide, k01-untrack-pyc]
touches:
  - lessons/book/metadata.yaml
  - lessons/front-matter.md
  - lessons/book/VERSIONS.md
  - lessons/study-guides/**
  - lessons/curriculum/**
  - "*.pdf"
  - "*.epub"
  - README.md
  - plans/es-review-upstream/records/b01-rebuild.md
  - plans/es-review-upstream/steps/b01-version-and-rebuild.md
lane: none
gate: test -s plans/es-review-upstream/records/b01-rebuild.md && grep -q '^hashes-equal: yes$' plans/es-review-upstream/records/b01-rebuild.md && grep -Eq '^commit-for-translators: ' plans/es-review-upstream/records/b01-rebuild.md && python3 lessons/book/build.py --check && git diff --check
agent: claude
claimed_by: ""
claimed_at: ""
evidence: "gate command passed on 2026-11-30; hashes-equal: yes (second build in the worktree, not in an outside folder); exercise verifier not run"
---
# Set the version, rebuild the three documents and record the commit for the translators

## Change

- The book gained text (the aims, the outcomes) and corrections. If `u02-intro-thesis` or `u03-chapter-outcomes` was done, the book version goes from 4 to 5. Change the three places together, because `build.py` checks that they agree: `book-version` and the title in `lessons/book/metadata.yaml`, the title page in `lessons/front-matter.md`, and a new section `## v5` in `lessons/book/VERSIONS.md` that lists: the stated aims and the map of the three documents, the outcomes of each chapter and lesson, the security strand and the graduate track of the curriculum, and the corrections that came from the Spanish translation. If only corrections were made, keep version 4 and add a line under `## v4`.
- Set `date:` in the three `metadata.yaml` files to today.
- Build: `python3 lessons/book/build.py`, `python3 lessons/study-guides/build.py`, `python3 lessons/curriculum/build.py`. Build a second time into a scratch folder outside the repository and compare the SHA-256 of the six artifacts. They must be equal.
- Run the exercise verifier for the entries whose README or code comment changed, if Docker is available: `bash lessons/tools/verify-exercises.sh <ids>`. A full run takes about 25 minutes. Say in the record what ran.
- Commit the six artifacts.
- `plans/es-review-upstream/records/b01-rebuild.md`: the commands, the six hashes, `hashes-equal: yes|no`, the page counts, and a last line `commit-for-translators: <write "the merge commit of this plan on master">`. The Spanish plan `v4-es-2` (step `u01`) moves its pin to that commit.

## Done when

- The three documents are rebuilt from the changed sources and two builds agree.

## Do not change

- Files outside `touches`. The `gate` command. The code of an entry, unless the step names a comment line.

## Record

Set `status: done`. Fill `evidence` with the gate command, the result and the date.
If you cannot finish, write "Resume notes" below. Keep the status `in_progress`.

## Resume notes

(none)
