# Evidence — issue #1622

- Issue: https://github.com/waigore/footballsim/issues/1622
- PRs: https://github.com/waigore/footballsim/pull/1629,
  https://github.com/waigore/footballsim/pull/1630 (merged)
- Container: [evidence/issue-1621](issue-1621)

## Expected

Suspend the eager `FixtureScheduler.apply` / `FixturesConstraints.scan` /
`LeagueInterest.resync` calls during a season boot, run one sequential
apply -> resync -> scan at the end, keep `note_install()` honest, and clear the
suspend flag on every abort/close/reset. Post-create checks include C-FIX and
C-INT.

## Proof

- `PLDatabase.defer_schedule` is held from `LeagueSeasonBoot` and cleared by
  `_finish`, `abort_create`, `_fail` and `PLDatabase.close()`.
- `FixtureScheduler.settle` is the single eager entry point and no-ops while the
  gate is held. League installs (#1629), cup groups, cup ties and the UEFA
  league phase (#1630) all route through it.
- `_finish` clears the gate, then runs `apply` -> `resync` -> `scan("fixtures")`
  and `InterestConstraints.scan("interest")`.

```text
max queries=48948 apply=1 scan=1 resync=1
RATCHET OK within the stored density ceilings
```

```text
$ gd-tools test tests/test_season_boot_budget.gd
one apply / one scan / one resync; pending installs 0; C-FIX and C-INT clean
2 passed, 0 failed
```

## Notes

Same determinism contract: the final apply runs on the whole calendar once, and
same-seed replay is exercised by the e2e all-leagues leg.
