# Evidence — issue #2482

- Issue: https://github.com/waigore/footballsim/issues/2482
- Parent: [#2481](evidence/issue-2481)
- PRs: https://github.com/waigore/footballsim/pull/2520 (merged)
- Platform(s) exercised: headless Godot tests on 1600x900 desktop and 913x411 phone layouts

## Expected

A read-only Friendly Tournament Hub for Audi Cup, Emirates Cup, International
Champions Cup and hosted nation cups, with knockout ties and winner banner or
live table standings, scoring note and round fixtures/results; played fixtures
and club names open their report or club page; active tournaments appear in a
separate Pre-season section on the Cups screen; Back restores the previous
screen; desktop and mobile are covered; wiki documents the hub.

## Proof

### Screenshots

![League cups](images/ux-pr2520-league-cups.png)

### Logs

```text
$ gd-tools test tests/test_league_surface.gd --test test_the_friendly_hub_views_knockout_and_table_tournaments
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd --test test_the_cups_screen_adds_a_separate_preseason_section
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd --test test_a_knockout_hub_shows_ties_and_a_winner_when_complete
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd --test test_a_table_hub_shows_standings_fixtures_and_a_winner
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd
83 passed, 0 failed (284.20s)

$ gd-tools test tests/test_friendlies_ui.gd
4 passed, 0 failed (5.33s)

$ gd-tools test tests/test_league_friendly_cups.gd
2 passed, 0 failed (2.35s)
```

## Notes

The hub view tests cover knockout (`Audi Cup`) and table (`Emirates Cup`,
`International Champions Cup`) formats, the hosted nation cup line, winner
banners after forcing every fixture, played-fixture report doors, club name
zones, phone tie height and standings rows.  The cups-screen test confirms the
`PRE-SEASON` section appears below domestic cards and disappears when no
friendly tournaments exist; `test_league_friendly_cups.gd` pins the tournament
helper and table-shape contracts.

Wiki updates: Friendlies (pre-season), UX — Cups, and DR-20261225-01.
