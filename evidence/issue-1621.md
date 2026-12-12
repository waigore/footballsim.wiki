# Evidence — issue #1621

- Issue: https://github.com/waigore/footballsim/issues/1621
- PRs: https://github.com/waigore/footballsim/pull/1627,
  https://github.com/waigore/footballsim/pull/1628,
  https://github.com/waigore/footballsim/pull/1629,
  https://github.com/waigore/footballsim/pull/1630 (all merged)
- Platform(s) exercised: macOS headless Godot 4.7.2 with
  `tools/ci/query_ratchet.gd` (seed 1200); GitHub Actions tier 1 (CI) and tier 2

## Expected

Cut max-leagues season create (all seed competitions + cups + 3 UEFA + 3
CONMEBOL, seed 1200) by at least 50% wall clock, and stop query bloat with
structural ratchets.

## Proof

### Measurement (seed 1200, local headless)

| Case | Queries before | Queries after | Wall before | Wall after |
|------|---------------:|--------------:|------------:|-----------:|
| Pinned: PL + LL + BSA, cups + continental | 39,386 | 25,415 | 2,328 ms | 1,758 ms |
| Max: every seed competition, cups + continental | 131,822 | 48,948 | 10,304 ms | 4,840 ms |

Wall cut on the max case: **53%**. Query cut: **63%**. Per-club density fell
78.89 -> 29.29; per-competition density 4,882 -> 1,813.

### Passes per boot (max case)

`FixtureScheduler.apply` / `FixturesConstraints.scan("fixtures")` /
`LeagueInterest.resync`: **59 / 58 / 58 -> 1 / 1 / 1**.

### Logs

```text
pinned queries=25415 per_club=15.21 per_competition=8471.67 wall=1758ms clubs=1671
  competitions=["PL", "LL", "BSA"] apply=1 scan=1 resync=1
max queries=48948 per_club=29.29 per_competition=1812.89 wall=4840ms clubs=1671
  competitions=27 apply=1 scan=1 resync=1
RATCHET OK within the stored density ceilings
```

```text
$ gd-tools test tests/test_season_boot_budget.gd
2 passed, 0 failed
```

CI runs: #1627 `tests` 4m40s, #1628 `tests` 4m17s, #1629 `tests` 4m21s,
#1630 `tests` 5m03s; e2e smoke legs green on each.

## Notes

Landed as a four-PR stack so each tier-1 run stays inside the 8-minute budget:

| PR | Scope | Issue tasks |
|----|-------|-------------|
| #1627 | table cache keyed on `db_epoch`; adds the `defer_schedule` gate | #1625 (cache) |
| #1628 | batched development / lineup / market writes | #1623, #1625, container SQL hygiene |
| #1629 | one calendar settle per league create; dirty-cell schedule index; tier-2 ratchet | #1622 (league installs), #1624, #1626 |
| #1630 | cup-group, cup-tie and UEFA installers join the same settle | #1622 (remaining installers) |

`MarketContracts.bootstrap` already wrote one statement per club inside one
transaction, so it was left unchanged; the remaining boot cost is the per-club
reads the repositories own.
