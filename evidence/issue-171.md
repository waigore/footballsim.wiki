# Evidence — issue #171

- Issue: https://github.com/waigore/footballsim/issues/171
- PR: [#178](https://github.com/waigore/footballsim/pull/178) — merged
  (af21aac); auto reports tag and show penalties
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900
  (`chrome_scale = 1.250`, design space 1280×720), and the phone design space
  913×514 by scaling the league layer; suites and the smoke run headless.
- Design: [DR-20261125-16](dr-20261125-16).

## Expected

- An `AUTO` match report can show a penalty goal with `(PEN)` and no assist.
- The scoreline still comes only from Poisson `sample()`; the tag never adds a
  goal, so the census story is unchanged.
- Same save seed and fixture reproduce the same penalty tags.
- Watched fixtures still use the engine's own events only.
- Desktop and phone report UI both show the mark.
- The auto clip of a tagged penalty is consistent with the row: a spot kick.
- Wiki updated for synthetic reports and a short Poisson note.

## Proof

### The report marks the spot kick

A settled `AUTO` matchday, Arsenal 7–1 Bournemouth, read as two club columns. The
three tagged penalties read on the scorer's name — `23' V. Gyökeres (PEN)`,
`24' B. Saka (PEN)`, `87' M. Ødegaard (PEN)` — with no assist in brackets, and
the commentary line says `PENALTY! … scores from the spot`. The other five goals
keep their assists. The score is still the Poisson sample's own 7–1.

![Desktop match report with (PEN) rows](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-171-report-desktop.png)

The same report at the phone design space, same rows and marks:

![Phone match report with (PEN) rows](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-171-report-phone.png)

### The day's results carry the mark too

The roundup rows for the whole matchday name each scorer and mark the penalties:
Gyökeres, Saka and Ødegaard for Arsenal, Kudus and Palmer in Chelsea–Tottenham,
Ndoye, Isak, Welbeck and Haaland elsewhere.

![Desktop results sheet with (PEN) entries](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-171-results-desktop.png)

![Phone results sheet with (PEN) entries](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-171-results-phone.png)

### The auto clip is a spot kick

Playing that goal's ▶ shows the taker alone over the ball at the spot, the keeper
on his line and everyone else outside the area. One strike later the ball is in
the net, the keeper is beaten, and the broadcast clock reads the report's minute
(23:00) as the scoreboard moves to 2–0.

![Penalty setup in the auto clip](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-171-clip-setup.png)

![Ball in the net in the auto clip](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-171-clip-net.png)

### Logs

```text
$ gd-tools test --coverage --parallel 4 tests/... (impacted league suites)
Test Results: 252 total, 252 passed, 0 failed — 24.00s
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (100% vs 80% required)
$ godot --headless --path . --script res://tools/e2e_smoke.gd
SMOKE OK MUN 1-3 MCI seed=1000 ticks=338637 wall=30.8s
```

## Notes

- Tags are seeded with the report (`test_penalty_tags_are_seeded_with_the_report`)
  and never change the goal count (`test_penalty_tags_never_change_the_goal_count`).
  The share sits at 12%, the engine's own share in the 12-match sample behind the
  constant.
- The flag survives a reopen (`match_event.penalty`, `goal_highlight.penalty`
  with an open-time column migration); saves written before it simply read
  open-play goals.
- The watched path is untouched: watched fixtures still store the engine's own
  goal and card rows (`LeagueHighlights.engine_events`).
- Wiki tasks done: Season (synthetic reports, goal clips), Poisson outcome model,
  [DR-20261125-16](dr-20261125-16) with changelog and index rows.
