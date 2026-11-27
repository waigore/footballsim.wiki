# Evidence — issue #321

- Issue: https://github.com/waigore/footballsim/issues/321
- PRs: https://github.com/waigore/footballsim/pull/330
- Platform(s) exercised: Linux desktop, headless — the defect is in the synthetic
  event sheet, so the proof is the rows the season writes, not a screen

## Expected

From the issue:

- After an injury event for a player, the same fixture's report has no later
  yellow, red, goal or assist for that player.
- AUTO synthetic events and any watched-path leftovers both obey that rule.
- Tests cover injury-then-card (and ideally injury-then-goal) on the AUTO path.
- The wiki follow-up is done with the fix.

## Proof

### Logs

One probe, run on `main` before the fix and on the fix branch after it. It sweeps
3600 seeded synthetic reports (four clubs × 300 seeds × 0/2/4 goals) and counts
every card, goal or assist that names a player at or after the minute he was
injured or sent off, every body claimed to leave twice, and every report whose
goal count drifted from the scoreline.

`godot --headless --path . --script res://tools/issue321_probe.gd`

```text
# before — main at 2e0fd63
reports=3600 exits=916 later_rows=136 double_exits=0 goal_drift=0 bad_reports=132
violation club=MCI seed=4 goals=0 fixture=gw01-MCI-X
  11 yellow M. Guéhi
  24 injury T. Reijnders
  39 yellow N. O'Reilly
  73 yellow T. Reijnders

# after — fix/321-no-involvement-after-exit
reports=3600 exits=984 later_rows=0 double_exits=0 goal_drift=0 bad_reports=0
sample club=MCI seed=9 goals=0 fixture=gw01-MCI-X
  13 yellow M. Nunes
  24 yellow M. Nunes
  37 injury P. Foden
```

The violation is the issue's own shape: an injury at 24', then a booking at 73'
for the same player. The same seed after the fix names nobody after his exit, and
`goal_drift=0` on both sides says the fix did not cost a single goal — the
scoreline still comes only from the Poisson sample.

### Tests

`tests/test_league_rules.gd`:

- `test_a_player_who_leaves_takes_no_further_part` — 720 seeded reports: no row
  at or after a player's exit minute, and no body leaves twice.
- `test_an_exit_never_costs_the_report_a_goal` — 120 seeds at four goals each:
  the goal count is always the scoreline's, including the seeds that lose a body.
- `test_a_watched_match_takes_an_injured_player_out_of_play` — the watched path:
  once the engine takes a body off, it is either replaced (its id leaves
  `by_id`, so the report cannot map a row to him) or sent off and skipped.

Impacted suites: 399 passed, 0 failed (151 s). Patch coverage 48/52 lines (92%,
gate 80%). `lint_arch` and `lint_docs_words` clean.

## Notes

- Merged in `4dd01b8` (PR [#330](https://github.com/waigore/footballsim/pull/330));
  the Injuries and Substitutions pages were pushed with the fix.
- Both paths are covered: the AUTO sheet is the one that drew the contradiction;
  the watched one books only bodies in a duel and drops a row it cannot map to a
  player, which the third test pins.
- The season reads its card and goal totals from these same rows
  (`LeagueSettle.auto`), so a departed player no longer reaches the disciplinary
  ledger either.
- Reports already stored in a save are untouched; only newly settled fixtures
  draw the new rows. No migration, no renamed save.
- Wiki: [Injuries](injuries) spells out the report rule for both paths;
  [Substitutions](substitutions) injury note says the same. No design record —
  the change enforces the rule the wiki already states ("An injured player never
  continues").
