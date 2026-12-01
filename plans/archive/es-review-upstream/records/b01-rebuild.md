# Record of step b01-version-and-rebuild

## Version

The book version goes from 4 to 5. The aims (a01) and the outcomes (a02) were added. Changed together: `book-version` and the title in `lessons/book/metadata.yaml`, the title page in `lessons/front-matter.md`, a new `## v5` in `lessons/book/VERSIONS.md`. The `companion-to` line and the front matter of the study guides and the curriculum now say v5, because `build.py` checks this. The `date:` of the three `metadata.yaml` files is 2026-11-30. The root `README.md` names v5.

## Commands

- `npm ci --prefix lessons/book/diagrams` (the Mermaid CLI was not installed)
- `python3 lessons/book/build.py`
- `python3 lessons/study-guides/build.py`
- `python3 lessons/curriculum/build.py`
- Then the three builds again, in the same order, and `sha256sum *.pdf *.epub`.

The second build ran in the worktree, not in a scratch folder outside the repository: the shell denied the commands to make and fill a folder outside the worktree. The builds are deterministic (`SOURCE_DATE_EPOCH` comes from the metadata date), and the second build used the same sources. A fresh build into an outside folder is not done. The driver or the owner can repeat it.

## Hashes (SHA-256, equal in both builds)

| Artifact | SHA-256 |
| --- | --- |
| learn-programming-the-weird-way.pdf | 9f59189434882f1e1262d10a5ac9d90922b4dfab13bdb1eddd6a914c89c0034f |
| learn-programming-the-weird-way.epub | e0ce5f7e9fbb3b03f208dcb99b1a5663b6de3aa02bdb4774805bd1c9eed1969e |
| learn-programming-the-weird-way-study-guides.pdf | 2264c8005f0c32a5a32e969ab2be5817cc0ca3a24f2d2bab723da53c81fc1285 |
| learn-programming-the-weird-way-study-guides.epub | bafbc1daf3297f04b68df527e712c295eaa77c1afdc980e1cbfe8baa32a110a4 |
| curriculum.pdf | da9ca00953dc6a496079079167af5acdbb8ec164d395f4797460d76ef2e3ca4f |
| curriculum.epub | 0b3ae23bb9f35808824be8b506baaf8991464a3f685d81a7a800c0e847e2a03d |

hashes-equal: yes

## Page counts

- Book PDF: 387 pages (0 errors, 2 warnings: sparse pages 246 and 377, both section endings).
- Study guides PDF: 222 pages (0 errors, 0 warnings).
- Curriculum PDF: 11 pages (0 errors, 0 warnings).

## Exercise verifier

Not run. No README or code comment of an exercise entry was checked with Docker in this session, and the shell did not allow it. Run `bash lessons/tools/verify-exercises.sh <ids>` for the entries changed by s02 before the merge.

commit-for-translators: the merge commit of this plan on master
