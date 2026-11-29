# Evidence — issue #622

- Issue: https://github.com/waigore/footballsim/issues/622
- PR: [#653](https://github.com/waigore/footballsim/pull/653) (squash merged); List A follow-up [#659](https://github.com/waigore/footballsim/pull/659) (squash merged)
- Design: [DR-20261129-09](dr-20261129-09)
- Rules: [Registration and associations](registration) · [Transfers](transfers)
- Platform(s) exercised: headless Godot 4.7.2 suite (desktop and mobile share the
  same sim and selection path).

## Expected

After a mid-season FA Cup appearance for Club A, the same player at Club B is
selectable in that cup until a second prior club or a same-round clash. After a
UEFA league-phase appearance for Club A he is skipped for Club B's UEFA XI unless
a listed exception applies, while his league fixtures stay open. The strongest XI
and `MarketRegistration.selectable` never pick a barred player, and force never
clears the tie.

## Proof

The full impacted suite ran 933 tests green with 81% patch coverage; the
tier-1 job's 36 selected suites passed in 4m57s.

```text
$ gd-tools test tests/test_cup_tied.gd ...
[OK] All 14 test(s) passed (the List A signing case included).

$ gd-tools test tests/test_market_registration.gd tests/test_market_move.gd \
    tests/test_market_constraints.gd tests/test_squad_quota.gd \
    tests/test_strongest_xi.gd tests/test_season_availability.gd ...
[OK] All 72 test(s) passed.

$ python3 tools/check_market_constraints.py --check --print-summary
39 predicates, 34 with tiers, 5 deferred
```

The new suite covers: a league fixture never cup-ties; one domestic cup never
bars another; a third domestic club is barred; the same round bars inside the
two-club cap; the EFL semi-final bars while the final stays open; the UEFA pool
bars a second club; a qualifying-only appearance frees the league phase; a new
season clears the tie; an unused substitute never counts; the strongest XI skips
a barred player; the match log hides the appearance rows used as the filter's
source; and a post-league-phase List A signing frees the UEFA knockout while the
league phase stays barred.
