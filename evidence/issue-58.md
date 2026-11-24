# Evidence — issue #58

- Issue: https://github.com/waigore/footballsim/issues/58
- PRs: https://github.com/waigore/footballsim/pull/65, coverage fix https://github.com/waigore/footballsim/pull/66
- Platform(s) exercised: Linux desktop (Godot 4.7.2, headless suites + a windowed capture run under Xvfb at 1600×900)

## Expected

A god-mode Premier League season: named saves, real or generated fixtures, a
Continue clock that auto-sims with Poisson or hands a match to the viewer,
synthetic scorers and cards, browseable calendars/table/reports, and a podium.

## Proof

### Screenshots

New League setup — name, fixture source, advance policy:

![New League setup](images/issue-58-wizard.png)

Hub on gameweek 9 — today's fixtures with AUTO/WATCH, the live table with zone
bands, `SUGGEST WATCHES`, and `CONTINUE`:

![League hub](images/issue-58-hub.png)

Full table with UCL / UEL / UECL / relegation bands and legend:

![League table](images/issue-58-table.png)

Month calendar with a fixture count per day and the selected day's fixtures:

![League calendar](images/issue-58-calendar.png)

Matchday roundup after Continue:

![Results roundup](images/issue-58-roundup.png)

A historical match report — score, goals, assists and cards:

![Match report](images/issue-58-report.png)

Season podium — champion, runner-up, European places, relegation, top scorer:

![Season podium](images/issue-58-podium.png)

### Logs

Season DB after a full simulated season (`user://saves/evidence-season-8.sqlite`):

```text
tables: career_stat, club, competition, fixture, league_fixture, league_player_stat,
        league_rules, league_table, match_event, metadata, player, save_meta,
        season_stat, sim_club_stat, sim_player_stat, sqlite_sequence, table_row
rules:  (3, 1, 4, 1, 1, 3, 38, '2026-08-15', '2027-05-22', 'fixture_days', 'generated')
fixtures: 380 rows, 38 gameweeks, 2026-08-15 .. 2027-05-22
played:   380
events:   assist 774, goal 1290, red 26, yellow 1355
scorers:  V. Gyökeres (ARS) 58, A. Isak (LIV) 56, J. Pedro (CHE) 47, E. Haaland (MCI) 41
top:      ARS 106 pts (149-30), LIV 93, CHE 91
bottom:   LEE 21, BUR 27, SUN 30
```

Suite run for the league work (72 tests, all suites under the 5 s per-test budget):

```text
test_league_rules 4 · test_league_save 7 · test_fixture_calendar 8 · test_match_events 7
test_strongest_xi 4 · test_league_season 9 · test_league_ui 11 · test_menu_nav 22
[OK] All 72 test(s) passed.
```

## Notes

- Every sub-issue has its own page: [#59](evidence/issue-59) saves and rules,
  [#60](evidence/issue-60) calendars, [#61](evidence/issue-61) season clock and
  outcomes, [#62](evidence/issue-62) synthetic events, [#63](evidence/issue-63)
  the surfaces, [#64](evidence/issue-64) wiki and docs.
- Goal totals follow the Poisson outcome model (base 1.65 / 1.45 goals per side,
  [DR-20261122-04](dr-20261122-04)); the season aggregates that model rather
  than retuning it.
- Screenshots come from `tools/league_shots.gd`, which runs the real scene and
  writes one PNG per pose.
- Sheet painting is a `# gd-tools: no cover` region (a rendered frame is needed
  to run it); the layout functions stay measured. #66 typed two ternaries so the
  two sheet files load under instrumentation instead of dropping out of the plan.
