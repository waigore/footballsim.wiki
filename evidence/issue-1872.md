# Evidence — issue #1872

- Issue: https://github.com/waigore/footballsim/issues/1872
- PRs: https://github.com/waigore/footballsim/pull/1874 (merged)
- Platform(s) exercised: Linux desktop (local gd-tools); GitHub Actions tier-2 / PR CI

## Expected

Scheduled tier-2 gate on `main` is green again: full-suite shards, query ceilings, and movement-final pass after the pre-season friendlies fallout is cleared.

## Proof

### Logs

Local prove of the previously red suites:

```text
gd-tools test tests/test_italian_pyramid.gd tests/test_spanish_pyramid.gd \
  tests/test_german_relegation.gd tests/test_position_race.gd \
  tests/test_market_constraints.gd
[OK] All 100 test(s) passed.

gd-tools test tests/test_wiki_season.gd
[OK] All 32 test(s) passed.

python3 tools/constraints/domain_market.py --self-test
self-test: the bad registry, plant, oracle and consumer shapes were caught
```

Failed tier-2 run before the fix: https://github.com/waigore/footballsim/actions/runs/49710003526

Failures cleared:

- Pyramid / wiki / position-race asserts that counted friendlies as league fixtures
- C-DATA-01 on friendly competitions at bootstrap
- Cold-open query ceilings (`league:hub`, `league:stats`) with DR-20261209-03
- movement-final soft `run_to_pass` band edge and noisy per-anchor Poisson smoke

## Notes

Sticky `ci-tier2` issue. Fix PR cites Refs #1872 only. After merge, mark this page ready for review.

### Merged

https://github.com/waigore/footballsim/pull/1874

