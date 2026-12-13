# Evidence — issue #1636

- Issue: https://github.com/waigore/footballsim/issues/1636
- PRs: #1645, #1646, #1649, #1650, #1651, #1652 (merged); #1655 restores the CI gate
- Platform(s) exercised: desktop + phone layout suites; headless sim

## Expected

The container tracks the five workstreams below; every task is done when the
code PRs merge and the wiki/formal follow-up is pushed.

## Proof

### Tests

```text
tests/test_league_auto_advance.gd     8/8
tests/test_league_interest_news.gd   7/7
tests/test_league_setup.gd           6/6
tests/test_league_reason.gd          6/6
tests/test_interest_constraints.gd  (registry 8 predicates; plants green)
```

### Notes

Sub-issue evidence: [#1637](evidence/issue-1637), [#1638](evidence/issue-1638),
[#1639](evidence/issue-1639), [#1640](evidence/issue-1640),
[#1643](evidence/issue-1643).
