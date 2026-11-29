# Evidence — issue #562

- Issue: https://github.com/waigore/footballsim/issues/562
- PRs: [#594](https://github.com/waigore/footballsim/pull/594) (squash merged)
- Platform(s) exercised: headless sim on macOS arm64; the same state feed drives
  desktop and mobile, so no separate render is needed for this counter.

## Expected

The hub caption's `N OF M PLAYED` counts every fixture the season owns —
league, domestic cup and UEFA — so a cup or UEFA row that has gone to full time
moves `N` instead of leaving the header at `0 OF 380 PLAYED`. Caption shape
stays `<date> · N OF M PLAYED`; league-only saves still show their league total.

## Proof

`LeagueSeasonState.build` now reads `LeagueFixtures.played()` and
`unplayed()` with no competition filter, which is the whole `league_fixture`
ledger. The per-competition `competitions[]` entries and table data still use
their own competition ids.

New tests:

- `test_league_cups.test_the_hub_counts_a_played_cup_tie_on_the_ledger` — a
  cup-running save reports a `total` above the league-only count, `played`
  equals the full ledger, and settling one pending cup tie adds exactly one to
  `played` while `total` holds.
- `test_uefa_season.test_the_hub_counts_every_league_and_continental_fixture` —
  a UEFA save's `played` / `total` equal the full ledger and exceed the
  Premier-League-only total.

Local run of the two touched suites:

```text
Test Results
 Total  Passed  Failed  Skipped  Duration
    22      22       0        0    6.93s
```

Impacted tier-1 suites locally: 640 cases green. CI `tests` job passed at 4m22s
on the merged head.

### Calendar consistency

`LeagueCalendar.open` already walks `season.record.fixtures.all()`, so its
per-day `played` / `n` counts include cup and UEFA rows; it needed no change.

## Notes

- Caption text is unchanged: `LeagueSheet.hub_caption` still paints
  `<date> · N OF M PLAYED` plus the existing settling suffix.
- Out of scope and untouched: club-encyclopedia `P`, league-table `P`, and
  per-competition standings.
- No wiki rules page changed; this is a count-scope fix, not a rules change.
