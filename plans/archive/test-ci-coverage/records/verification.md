# Verification

The native comparison used separate clean detached clones at `af4ef8f893a94dc796606b9ecf499e257dd58d1c` and `fb6e8e5a37de0532cd92adbc9423d4d0135f24ff`. The timed gate ran plan preflight, local Python unittest discovery and the existing PDF gate's source checks, editorial regressions, full diagram check, PDF fixtures and all three release builds. Each build wrote to a distinct scratch output directory. Both revisions used the same Python 3.12.3 environment, Node 24.15.0, Mermaid CLI 12.2.0, Chrome headless shell 147.0.7727.15, Pandoc 3.1.3 and WeasyPrint 70.0. Both began with copies of the same warm diagram cache. Pair 2 reversed the order.

| Pair | Baseline seconds | Candidate seconds |
| --- | ---: | ---: |
| 1 | 134.28 | 133.47 |
| 2 | 139.52 | 147.15 |
| 3 | 132.03 | 136.24 |
| Median | 134.28 | 136.24 |

One pair was faster and two were slower. The ranges overlapped and the
publication steps dominated elapsed time, so these runs establish no clear
end-to-end timing effect from heading reuse.

The three comparisons matched all 165 previous test IDs and exercised four added regression tests, with zero skips. The full diagram gate checked 80 diagrams. Each release built and checked the book, study-guide and curriculum PDF and EPUB. The six outputs matched byte for byte within each pair. PDF lint scanned 393 book pages, 224 guide pages and 12 curriculum pages, with zero errors and the same 7, 1 and 1 warnings respectively. These runs produced scratch artifacts. The published files in the checkout stayed byte-identical.

The [assertion map](assertions.md) records the separate check boundaries. Tests verify repeated and normalized links, changing and then deleting a target, and the exact text handed from curriculum validation to rendering. [The reuse record](reuse.md) compares the heading-read counts and isolated validation timings separately from the full publication gate.

The PDF release workflow retains its pull-request, master push and manual dispatch entry points, job names, tool settings and failure-only lint artifact. The sandbox workflow has its own manual scope, Linux and Windows jobs. Its automated routing and guarded inputs are unchanged. The previous manual run is historical evidence and is outside the current PR verification.

In a detached baseline checkout with only the new tests copied over, the two
guide read-count assertions failed on 107 and 2 reads where one was expected.
The curriculum render assertion failed when the baseline reread the source.
The candidate passed all three controls.

The successful hosted implementation run took 321 seconds. Its baseline job
took 469 seconds on a separate runner. Dependency setup and the source and
release stages accounted for most of the difference. The failure-only lint
artifact was absent on both successful runs.

## Hosted implementation candidate

[PR #71](https://github.com/dullroar/learn-programming-the-weird-way/pull/71) had base `af4ef8f893a94dc796606b9ecf499e257dd58d1c`, implementation head `fb6e8e5a37de0532cd92adbc9423d4d0135f24ff` and synthetic candidate `6f71438e1e0e55583c2223dd39d071fa6c9b3a30`. The candidate had the recorded base and head parents and its tree matched the head tree.

- `.github/workflows/pdf-release-gate.yml` attempt 1 completed with `pdf-release` (success). The job log confirms checkout `6f71438e1e0e55583c2223dd39d071fa6c9b3a30`. [Actions run](https://github.com/dullroar/learn-programming-the-weird-way/actions/runs/49047060740)

The archive update requires an independent exact-head run before merge. The PR keeps that final hosted result and merge record.
