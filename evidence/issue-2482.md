# Evidence — issue #2482

- Issue: https://github.com/waigore/footballsim/issues/2482
- Parent: [#2481](evidence/issue-2481)
- PRs: https://github.com/waigore/footballsim/pull/2520 (merged), https://github.com/waigore/footballsim/pull/2543 (merged), https://github.com/waigore/footballsim/pull/2563 (merged)
- Platform(s) exercised: headless Godot tests on 1600x900 desktop and 913x411 phone layouts; live Xvfb 1600x900 UX captures on desktop and phone density

## Expected

A read-only Friendly Tournament Hub for Audi Cup, Emirates Cup, International
Champions Cup and hosted nation cups, with knockout ties and winner banner or
live table standings, scoring note and round fixtures/results; played fixtures
and club names open their report or club page; active tournaments appear in a
separate Pre-season section on the Cups screen; Back restores the previous
screen; desktop and mobile are covered; wiki documents the hub.

## Proof

### Screenshots

Cups screen with domestic cups off — the Pre-season heading sits below the
no-cups note and no longer overlaps it:

![Cups screen with pre-season section](images/ux-pr2543-live-league-cups.png)

Friendly Tournament Hub, knockout format (Audi Cup), desktop — host/venue,
semi-finals, final, third place, scores and winner banner:

![Knockout hub desktop](images/ux-pr2563-friendlies-knockout.png)

Friendly Tournament Hub, table format (Emirates Cup), desktop — scoring note,
standings with column headers (`# CLUB P W D L GF GA GD PTS`), round fixtures,
results and winner banner:

![Table hub desktop](images/ux-pr2543-friendlies-table.png)

Phone layouts (touch rows and readable overflow):

![Knockout hub phone](images/ux-pr2563-friendlies-knockout-phone.png)
![Table hub phone](images/ux-pr2543-friendlies-table-phone.png)

### Logs

```text
$ gd-tools test tests/test_league_surface.gd --test test_the_cups_screen_adds_a_separate_preseason_section
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd --test test_a_table_hub_shows_standings_fixtures_and_a_winner
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd --test test_the_friendly_hub_views_knockout_and_table_tournaments
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd
83 passed, 0 failed (284.20s)

$ gd-tools test tests/test_friendlies_ui.gd
4 passed, 0 failed (5.33s)

$ gd-tools test tests/test_league_friendly_cups.gd
2 passed, 0 failed (2.35s)
```

## Notes

The revision covers the three review gaps: the Cups screen Pre-season heading
clears the no-domestic-cups note when domestic cups are off; table-format
Friendly Tournament Hubs keep their sticky standings header after the body
separates pinned items; and the evidence shows the knockout and table hubs on
desktop and phone. PR #2563 then fixed the knockout hub winner to read the
final instead of the third-place tie and restored reused round headings, so
the Audi Cup screenshots now show Tottenham Hotspur as winner and the phone
view keeps its THIRD PLACE heading.

Wiki updates: Friendlies (pre-season), UX — Cups, UX — League season, and
DR-20261225-01.
