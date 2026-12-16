# Evidence — issue #1799

- Issue: https://github.com/waigore/footballsim/issues/1799
- Sub-issues: #1800 wiki/Design Record, #1801 schema/mint/pairing/settle, #1802 friendly cups, #1803 UX, #1804 formal verification
- PRs (all merged):
  - [#1826](https://github.com/waigore/footballsim/pull/1826) — core schema, mint, cups and auto settlement foundation
  - [#1832](https://github.com/waigore/footballsim/pull/1832) — boot mint and league table/fixture guards
  - [#1837](https://github.com/waigore/footballsim/pull/1837) — rollover mint
  - [#1845](https://github.com/waigore/footballsim/pull/1845) — calendar marks, filter and headings
  - [#1846](https://github.com/waigore/footballsim/pull/1846) — formal verification domain, oracle, plants and fuzz
  - [#1840](https://github.com/waigore/footballsim/pull/1840) — billing, neutral venue and watch rules
  - [#1848](https://github.com/waigore/footballsim/pull/1848) — advance-to-date, watched friendlies and neutral venue rules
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
- [DR-20261215-07](dr-20261215-07) accepted Design Record; [Design Records](design-records)
  and [Design Changelog](design-changelog) updated. The Design Record links in
  [Friendlies (pre-season)](friendlies), [Season](season) and
  [UX — League season](ux/league-season) now point to `dr-20261215-07`, and the
  Full-table clauses on the UX page point to [DR-20261215-06](dr-20261215-06).
- [Friendlies constraints](Friendlies-constraints) registry/prose mirror page.

### Formal verification

```text
python3 tools/constraints/run_constraints_lint.py
All 32 domains and the cross-domain pass passed.
python3 tools/constraints/check.py --domain friendlies --check --print-summary
8 predicates, 8 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
python3 tools/constraints/check.py --domain friendlies --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 15 plants, 1 controls, 0 alloy maps
python3 tools/constraints/check.py --domain friendlies --oracle scripts/sim/league/friendlies_constraints.gd
(exit 0)
python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (784 .gd files, 8 hubs)
python3 tools/lint/lint_docs_words.py
All 39 docs ≤ 500 words.
```

Tier A runtime oracle `FriendliesConstraints.scan("friendlies")` proves the eight
`C-FRIEND` predicates; the plant corpus trips each predicate and keeps its
must-miss control clean; the seeded fuzz suite re-mints the window across seeds
and asserts every predicate stays green.

### Code and tests

```text
gd-tools test tests/test_friendlies_mint.gd tests/test_friendlies_constraints.gd \
  tests/test_friendlies_fuzz.gd tests/test_friendlies_ui.gd \
  tests/test_friendlies_billing.gd tests/test_friendlies_flows.gd
[OK] All 23 test(s) passed.
```

Each PR's impacted-suite coverage run passed in CI, including the full 8-minute
tier-1 gate and the desktop/phone `ux-vlm` visual gate on the UI PRs.

The mint suite covers the pre-season window, clock opening, 3–5 tie band, neutral
venue and cross-nation preference, all three borrowed cup formats plus hosted
cups, Continue settling without table/cup-tied/stats/card effects, injury carry,
followed-club Advance-to-date stop, watched-friendly engine settlement, and
rollover minting the next pre-season window.

The UI suite covers season-friendly billing/captions (no league matchday), neutral
venue reading, the calendar `FRIENDLY` filter, and calendar `FRIENDLY` / cup names.

### Full impacted suites

```text
Covered by the per-PR tier-1 impacted suites on each merged PR:
#1826 core / #1832 boot / #1837 rollover / #1845 calendar / #1846 formal /
#1840 billing / #1848 flows — all green in CI with >= 80% patch coverage.
```

## Notes

- Save schema adds `league_fixture.venue`; friendly competitions are competition
  kind `friendly` written into the save copy, with no change to the shipped seed.
- Screenshots for the UI gates:
  [league-calendar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-friendlies-league-calendar-1600.png),
  [league-hub](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-friendlies-league-hub-1600.png),
  [new-league](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-friendlies-new-league-1600.png),
  [load-league](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-friendlies-load-league-1600.png).
- Wiki changes pushed directly to the wiki repository; code PRs link this page.
