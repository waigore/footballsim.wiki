# Evidence — issue #1339

- Issue: https://github.com/waigore/footballsim/issues/1339
- PRs: https://github.com/waigore/footballsim/pull/1396 (merged `c63abb6f`)
- Platform(s) exercised: macOS Retina desktop at 1600×900 through the real
  `main.tscn` scene (in-engine viewport capture), plus the headless commentary,
  engine and goal-highlight suites.

## Expected

A goal's commentary names the score in fixture order — home short, home goals,
away goals, away short — after the goal, on the live line, in a stored clip and
therefore in the report. Lead words stay scorer-relative, and headers and every
other score surface are unchanged.

## Proof

### The report, after an away goal

Arsenal 3 – 1 Bournemouth. The 7' line is Bournemouth's equaliser and reads
`ARS 1-1 BOU` — home first — while the header above reads the same order. The
printed commentary of the same report:

```text
IT'S IN! V. Gyökeres scores — ARS 1-0 BOU. ARS lead!
IT'S THERE! A. Semenyo scores — ARS 1-1 BOU. Level!
GOAL! V. Gyökeres scores — ARS 2-1 BOU. ARS lead!
IT'S IN! L. Trossard scores — ARS 3-1 BOU. ARS lead!
```

Before the change the second line printed `BOU 1-1 ARS` because the scoreline
was built from the scoring club.

![Match report with home-first commentary](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1339-report-desktop.png)

### The three producers agree

```bash
gd-tools test tests/test_commentary.gd tests/test_engine_rules.gd tests/test_goal_highlights.gd
# [OK] All 129 test(s) passed.
```

- live feed / report: `test_a_goal_reads_the_score_home_first` — an away goal
  (`MKD 1-2 BUR`) and a home goal (`MKD 1-0 BUR`) both print fixture order and
  name the side that just went ahead.
- stored clip: `test_an_away_goal_line_keeps_the_fixture_order` — the clip
  helper reads `MUN 1-2 MCI` for an away goal.
- renderer: `test_render_rebuilds_every_engine_event_line` and
  `test_a_stored_goal_event_without_fixture_fields_still_renders` — the new
  event shape renders home-first and a goal saved before the change keeps its
  own recorded shape.

## Notes

The invariant is suite-only (no new registry domain): after a goal the
commentary scoreline is home–away. Recorded as
[DR-20261208-04](dr-20261208-04); the wiki follow-up is
[UX — League season](ux/league-season) (Report).
