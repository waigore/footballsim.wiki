# Evidence — issue #1799

- Issue: https://github.com/waigore/footballsim/issues/1799
- Sub-issues: #1800 wiki/Design Record, #1801 schema/mint/pairing/settle, #1802 friendly cups, #1803 UX, #1804 formal verification
- PRs: (to be added after merge)
- Platform(s) exercised: headless desktop engine; UI layouts exercised at desktop and phone viewports in tests

## Expected

Add a real pre-season window to league-season saves: auto-minted one-off friendlies
and friendly cups on the shared calendar before the first competitive matchday,
with Watch and Continue behaving like the rest of the season. Pre-season friendlies
and cups appear on the calendar before matchweek one; Continue and Watch work;
results never change the table, cup-tied, season stats ledger, or season cards;
injuries may persist; the wiki is updated; friendlies formal predicates are
machine-checked.

## Proof

### Rules and Design Record

- [Friendlies (pre-season)](friendlies) new rules page.
- [Season](season) pre-season section and clock/Advance-to-date updates.
- [Domestic cups and supercups](domestic-cups) friendly-cup separation and supercup
  order.
- [DR-20261215-07](dr-20261215-06) accepted Design Record; [Design Records](design-records)
  and [Design Changelog](design-changelog) updated.
- [Friendlies constraints](Friendlies-constraints) registry/prose mirror page.

### Formal verification

```text
python tools/constraints/run_constraints_lint.py
All 32 domains and the cross-domain pass passed.
python tools/constraints/check.py --domain friendlies --check --print-summary
8 predicates, 8 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
python tools/constraints/check.py --domain friendlies --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 15 plants, 1 controls, 0 alloy maps
python tools/constraints/check.py --domain friendlies --oracle scripts/sim/league/friendlies_constraints.gd
```

Tier A runtime oracle `FriendliesConstraints.scan("friendlies")` proves the eight
`C-FRIEND` predicates; the plant corpus trips each predicate and keeps its
must-miss control clean; the seeded fuzz suite re-mints the window across seeds
and asserts every predicate stays green.

### Code and tests

```text
gd-tools test --timeout 300 tests/test_friendlies_mint.gd
[OK] All 8 test(s) passed.
gd-tools test --timeout 300 tests/test_friendlies_constraints.gd
[OK] All 6 test(s) passed.
gd-tools test --timeout 300 tests/test_friendlies_fuzz.gd
[OK] All 3 test(s) passed.
gd-tools test --timeout 300 tests/test_friendlies_ui.gd
[OK] All 4 test(s) passed.
```

The mint suite covers the pre-season window, clock opening, 3–5 tie band, neutral
venue and cross-nation preference, all three borrowed cup formats plus hosted
cups, Continue settling without table/cup-tied/stats/card effects, injury carry,
followed-club Advance-to-date stop, watched-friendly engine settlement, and
rollover minting the next pre-season window.

The UI suite covers season-friendly billing/captions (no league matchday), neutral
venue reading, the calendar `FRIENDLY` filter, and calendar `FRIENDLY` / cup names.

### Full impacted suites

```text
1364 passed (run before final docs edits; engine leak warnings only in parallel)
```

## Notes

- Save schema adds `league_fixture.venue`; friendly competitions are competition
  kind `friendly` written into the save copy, with no change to the shipped seed.
- Wiki changes pushed directly to the wiki repository; code PRs link this page.
