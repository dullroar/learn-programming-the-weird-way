# Record of b01-version-and-rebuild

Decision `b05-version`: the book is version 6.

## The version

Changed to v6: `book-version` and `title` in `lessons/book/metadata.yaml`; the title page in `lessons/front-matter.md`; `companion-to` in the metadata of the study guides and the curriculum; the front matter of both; the root `README.md` sentence; the version test in `lessons/book/test_study_guides.py` (it had `v5` in two places, both rewritten; the second one is a deliberate wrong value `v3`, left as it was). `lessons/book/VERSIONS.md` has a new `## v6` section.

## Commands

Two builds, each into its own scratch folder (`--artifacts-dir`), one after the other:

```
python3 lessons/book/build.py --release --artifacts-dir <folder>
python3 lessons/study-guides/build.py --release --artifacts-dir <folder>
python3 lessons/curriculum/build.py --artifacts-dir <folder>
```

The Mermaid CLI came from `npm ci --prefix lessons/book/diagrams`. The root files came from the same three commands without `--artifacts-dir`.

## The six hashes (SHA-256)

Build A and build B gave the same value for every file.

| File | SHA-256 |
| --- | --- |
| `learn-programming-the-weird-way.pdf` | `02346ddb2d006470bb361e59f9a9c3aa9789498598e9c338c14e15e3112ae7ae` |
| `learn-programming-the-weird-way.epub` | `93d152f9804d771dfffcd1d4d72f771df9f8d8bfc442b937499ab7a5d8af7dda` |
| `learn-programming-the-weird-way-study-guides.pdf` | `72926fd8b67776daa6b4157a2ed75f82adebb2f6c4c7afb7abe297812bcf7848` |
| `learn-programming-the-weird-way-study-guides.epub` | `eac42edfb7a1c750db09e104877847136a290d7623f9a41307ef65a8746eff6a` |
| `curriculum.pdf` | `06e3de3ced2dfcb926b9ed2237f65966c6617665d3fc3a4c10b49e81d4908ee6` |
| `curriculum.epub` | `584b321d1cfa2d36f459bdb0eaa96bea54139d55da355c070b91533250effcef` |

hashes-equal: yes

## Page counts

- Book: 392 pages.
- Study guides: 224 pages.
- Curriculum: 12 pages (the build allows at most 12).

## Tests

Each `lessons/book/test_*.py` was run alone.

| Test file | Result |
| --- | --- |
| `test_chapter_references.py` | pass |
| `test_cs.py` | pass |
| `test_curriculum.py` | pass |
| `test_diagrams.py` | pass |
| `test_document_links.py` | pass |
| `test_editorial.py` | pass |
| `test_outline.py` | pass |
| `test_pdf_lint.py` | pass, after one correction (see below) |
| `test_repo_identity.py` | pass |
| `test_repo_links.py` | pass |
| `test_study_guides.py` | pass |

Correction: `test_real_front_matter_and_footer` in `test_pdf_lint.py` expected 3 pages for the real front matter plus one text page. The front matter now has a page with the pointer to the Spanish edition (step x01), so the right count is 4. The test now says 4 and names the four pages.

all-book-tests: pass

## The workflow commands

`.github/workflows/pdf-release-gate.yml`:

| Command | Result |
| --- | --- |
| `npm ci` in `lessons/book/diagrams`, apt and pip installs | run here as `npm ci --prefix lessons/book/diagrams`; the apt and pip installs are not run here (the tools are already installed) |
| `python lessons/book/build.py --check` | pass |
| `python lessons/study-guides/build.py --check` | pass |
| `python lessons/curriculum/build.py --check` | pass |
| `test_cs.py`, `test_study_guides.py`, `test_curriculum.py`, `test_editorial.py`, `test_repo_links.py`, `test_repo_identity.py` | pass |
| `python lessons/book/build.py --check-diagrams` | pass (79 diagrams, all at 79% scale or more) |
| `python lessons/book/test_pdf_lint.py` | pass |
| build and lint with `--release --artifacts-dir` for the book, the study guides and the curriculum | pass (book and study guides run as above; the curriculum with `--release` into `lessons/book/out/pdf-lint/ci-release`, 0 errors) |
| upload of the lint findings | not run here: it is a GitHub Actions step |

`.github/workflows/sandbox-gate.yml`: not run here. It builds Docker images and runs `sandbox/run.sh` (Linux job), and it uses Windows Sandbox (Windows job). This machine has no Docker daemon for the job and no Windows runner in this step, and the step changes no program.

## PDF lint

`lessons/book/lint_pdf.py` ran inside each `--release` build, as the workflow does. Errors: 0 in all three documents.

Warnings (all PDF-009, "sparse page; may be an intentional section ending"):

- Book, 7 warnings: page 3 (the paragraph that points to the Spanish edition), pages 24, 188, 315 and 344 (the part title pages for Parts I to IV), page 249 (the end of the last concept index) and page 382 (the end of a chapter).
- Study guides, 1 warning: page 3 (the paragraph that points to the Spanish edition).
- Curriculum, 1 warning: page 2 (the same paragraph).

Every warning is a page that is short on purpose. No correction is needed.

## Other

- The root PDF and EPUB files are the new build.
- The text of the book, the study guides and the curriculum was checked for the text "Prefieres leer en español" (it is in each PDF) and "four dimensions marked L" (it is not in the curriculum PDF).

commit-for-translators: the merge commit of this plan on master

all-book-tests: pass
