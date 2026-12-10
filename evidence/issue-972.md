# Evidence — issue #972

- Issue: https://github.com/waigore/footballsim/issues/972
- PRs: https://github.com/waigore/footballsim/pull/1546 (merged)
- Platform(s) exercised: macOS desktop at 1600×900 and phone design space at
  913×411 (the HUD's compact pose)

## Expected

The two defending instructions are named once, use closed values, are wired
into club kickoff defaults and manager dugout calls, and the live match HUD
shows both boards and the manager call history in a non-blocking window on
desktop and phone.

## Proof

### Screenshots

Desktop broadcast with the dugout open, both boards side by side and the
newest-first call feed:

![Dugout on desktop](images/issue-972-dugout-desktop.png)

Phone design space with the same window above the commentary panel and control
bar; the footer names the scroll cue:

![Dugout on phone](images/issue-972-dugout-phone.png)

### Logs

The capture prints both boards and the feed it drew:

```text
BOARD 0 ["MANAGER  R. Amorim", "SHAPE    4-2-3-1 · positive",
 "DEFEND   MAN MARKING · HIGH PRESS TRIGGER", "SHIFTS   higher line",
 "LINE 0.60  PRESS 0.57  TEMPO 0.60  WIDTH 0.56",
 "CHANGES 1/3   SUBS 0/5   WINDOWS 0/3"]
BOARD 1 ["MANAGER  P. Guardiola", "SHAPE    4-2-3-1 · positive",
 "DEFEND   ZONAL MARKING · STANDARD PRESS", "SHIFTS   less pressing",
 "LINE 0.67  PRESS 0.67  TEMPO 0.56  WIDTH 0.65",
 "CHANGES 1/3   SUBS 0/5   WINDOWS 0/3"]
FEED ["63'  MCI  P. Guardiola  fatigue · less pressing",
 "63'  MUN  R. Amorim  chasing · higher line · high press trigger"]
GEOMETRY desktop window=[P: (420.0, 131.0), S: (760.0, 392.0)]
 controls=[P: (290.0, 834.0), S: (1020.0, 46.0)]
GEOMETRY phone window=[P: (164.0, 163.0), S: (725.0, 118.0)]
 controls=[P: (24.0, 345.0), S: (865.0, 46.0)]
```

The constraint domain passes its registry, plants and oracle checks:

```text
4 predicates, 4 with tiers, 0 deferred, 8 plants, 1 controls, 0 alloy maps
```

The marking suites pass:

```text
tests/test_marking_constraints.gd + tests/test_marking_fuzz.gd — 9/9 passed
tests/test_tactics.gd + tests/test_managers.gd — 44/44 passed
tests/test_hud_dugout.gd + tests/test_hud_chrome.gd + tests/test_match_input.gd — 101/101 passed
tests/test_match_shape_constraints.gd + tests/test_match_movement_fuzz.gd + tests/test_match_oop_block.gd — 49/49 passed
tests/test_engine_rules.gd + tests/test_match_laws.gd + tests/test_match_stats.gd +
 tests/test_match_engine_fuzz.gd — 224/224 passed
```

## Notes

The desktop window clears the control bar and sits inside the pitch band. The
phone window clears the scoreboard, stats card, HUD pill and control bar; the
compact pose stacks the boards and the feed and scrolls with a drag or the
wheel. The screenshots show the call feed carrying the reason (`chasing`,
`fatigue`) and the plain-English labels (`higher line`, `high press trigger`,
`less pressing`).

The wiki tasks are tracked on Live tactics, Match AI, Marking constraints,
Constraints registry and [DR-20261210-04](../dr-20261210-04). The code tasks are
the tactics validation/labels, club and manager wiring, the marking constraint
domain, and the live dugout window.
