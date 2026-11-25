# Evidence — issue #162

- Issue: https://github.com/waigore/footballsim/issues/162
- PRs: [#170](https://github.com/waigore/footballsim/pull/170) — auto goal clips
  are simulated, and BACK sits top-left on the report;
  [#177](https://github.com/waigore/footballsim/pull/177) — the clip clock reads
  the report's minute at the crossing
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900
  (`chrome_scale = 1.250`, design space 1280×720); suites, smoke and the clip
  packs headless.
- Design: [DR-20261125-15](dr-20261125-15) (supersedes DR-20261124-04).

## Expected

- `WATCH` report ▶ clips still come from the actual sim capture.
- `AUTO` report ▶ clips are physics-simulated plausible plays, seeded, that
  finish with the report's scorer, assist and minute.
- Match report `BACK` is top-left; the bottom-bar `BACK` on that sheet is gone.
- Wiki pages say the same.

## Proof

### The AUTO clip is a simulation

Six poses of one settled `AUTO` goal (Arsenal v Bournemouth, 47' M. Ødegaard),
drawn from the pack the report plays: gold is the finishing side, blue the
defence, white the ball. The striker collects the pass around the centre, drives
into the box, and the ball is in the net in the last panel; the defensive block
and the keeper move with it.

![Six poses of one auto clip](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-162-clip-frames.png)

The same clip on the broadcast — the build-up (34:5x) and the finish, where the
clock reads 47:00 and the scoreboard moves to 1–1 exactly as the ball crosses the
line:

![Clip build-up](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-162-clip-play.png)

![Clip goal frame](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-162-clip-goal.png)

### The report keeps BACK in the header

`BACK` sits top-left in the league's header lane, the title moves to the league
title lane beside it, and the sheet has no bottom bar — the goal rows run to the
window's edge:

![Match report, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-162-report.png)

### Logs

```text
$ gd-tools test (15 impacted league suites, --coverage)
[OK] All 240 test(s) passed.
Patch coverage gate: PASS (97% vs 80% required)

$ godot --headless --path . --script res://tools/e2e_smoke.gd
SMOKE OK MUN 1-3 MCI seed=1000 ticks=338637 wall=30.1s

$ python tools/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05).
```

Seed sweep on the generator (60 home goals, 30 away solo goals): every clip
scored, the ball rested inside the goalmouth, and the goal landed at 5.75–6.58 s
into the ten-second clip.

```text
MISSES [] first_goal_min=5.75 last=6.58
AWAY-SOLO MISSES []
```

## Notes

- The clips are drawn lazily: a settled matchday still stores recipes, and the
  vignette runs the first time a report asks for one.
- `WATCH` path unchanged: `HighlightDirector.capture` → `GoalHighlight.from_snapshots`.
- The report's `BACK` corner is the piece #162 asked for; #163 (PR #176) carries
  the same rule to the other sheets.
