# Evidence — issue #422

- Issue: https://github.com/waigore/footballsim/issues/422
- Parent: #420 — shipped by [PR #464](https://github.com/waigore/footballsim/pull/464); the shared proof lives in [evidence/issue-420](issue-420).

## Expected

A save with Serie A and Serie B settles its movers once, matches the wiki bands,
covers both the 14-point skip and the full bracket, marks one extra `RELEGATED`
club through the play-out with no Serie C destination, and never re-settles on
reopen.

## Proof

```text
$ gd-tools test tests/test_italian_pyramid.gd
12 tests, 12 passed (5.5 s)

$ gd-tools test --parallel 4 <the 41 tier-1 suites>
280 tests, 280 passed (41 s)
```

Pinned by `tests/test_italian_pyramid.gd`: the pair's calendars (760 fixtures,
38 matchdays), `serie_b_six`'s preliminaries/semi-finals/final and their hosts,
the play-out's two legs and its relegated loser, three up and three down with
Serie A and Serie B still 20 clubs each, the 14-point boundary (a 14-point gap
does not skip; 15 does), the skip's third promotee, one summary settling one
swap, and a lone Serie A playing no Italian tie.
