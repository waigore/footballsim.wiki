# Evidence — issue #1626

- Issue: https://github.com/waigore/footballsim/issues/1626
- PRs: https://github.com/waigore/footballsim/pull/1629 (merged)
- Container: [evidence/issue-1621](issue-1621)

## Expected

Hard structural ceilings plus a pinned, expansion-proof query ratchet in CI.

## Proof

### Structural (tier 1)

`tests/test_season_boot_budget.gd` creates a season with cups and UEFA and
requires, after boot:

- `FixtureScheduler.apply_calls == 1`
- `FixturesConstraints.scan_calls == 1`
- `LeagueInterest.resync_calls == 1`
- `LeagueInterest.pending_installs() == 0`
- `FixturesConstraints.scan("fixtures")` and `InterestConstraints.scan("interest")`
  report ok

`tests/test_boot_write_budget.gd` pins `dev_queries <= ceil(players / 40) + 5`
and the table-cache behaviour.

### Pinned query ratchet (tier 2)

`tools/ci/query_ratchet.gd` builds two pinned cases (seed 1200): three leagues,
then every seed competition, both with cups and continental entries. It stores
per-club and per-competition query density with headroom
`max(measured + 10, measured * 1.05)` in `tools/arch/query_ratchet.json`.

```text
max queries=48948 per_club=29.29 per_competition=1812.89
pinned queries=25415 per_club=15.21 per_competition=8471.67
RATCHET OK within the stored density ceilings
```

`.github/workflows/tier2.yml` gains the `query-ratchet` job (Godot headless,
import, run the tool, upload the measurement and per-statement trace).

## Notes

Per-unit ceilings mean a new league in the seed cannot trip the gate unless it
raises the cost per club or per competition. A cheaper run writes
`--write-candidate` for an agent to land; raising a ceiling needs a cited
Design Record, matching the cold-open ceiling guard.
