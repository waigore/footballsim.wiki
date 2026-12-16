# Evidence — issue #1805

- Issue: https://github.com/waigore/footballsim/issues/1805
- PRs: [#1806](https://github.com/waigore/footballsim/pull/1806) (merged)
- Platform(s) exercised: headless test suite; UX catalogue captures at desktop 1600x900

## Expected

With Auto advance on and a non-empty Teams of Interest shortlist, starting a
season should seek the next ToI stop when the opening day has no followed
fixture or ToI News. The same seek applies after the NEW SEASON rollover and
when leaving Player Brief for the hub. A day with a followed fixture stays put.

## Proof

### Screenshots

UX catalogue hub capture carried by the fix PR:

![League hub](images/ux-issue1805-league-hub.png)

Load League capture carried by the fix PR:

![Load League](images/ux-issue1805-load-league.png)

### Logs

The fix PR's Auto advance and setup suites are green on current `main`:

```text
gd-tools test tests/test_league_auto_advance.gd tests/test_league_setup.gd

Total 30 | Passed 30 | Failed 0 | Skipped 0
```

Named regression checks:

```text
test_setup_start_seeks_the_next_followed_fixture
test_seek_interest_stays_when_followed_fixtures_are_due
test_seek_interest_guards_and_player_brief_continue
```

## Notes

- `LeagueSeasonDoors.seek_interest` is called after setup START/SKIP, after the
  NEW SEASON rollover (`LeagueSaveDoors.start_season`), and when Player Brief
  closes to the hub. It delegates to the existing Continue/Auto advance path
  and stays put when the day already has a followed fixture or unviewed ToI
  News.
- Wiki follow-up done: [Season §Auto advance](season) now documents the entry
  seek behaviour. Formal verification is N/A (UI entry into existing Auto
  advance; no new sim invariant, no C-INT change).
