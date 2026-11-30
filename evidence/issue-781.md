# Evidence — issue #781

- Issue: https://github.com/waigore/footballsim/issues/781
- PRs: https://github.com/waigore/footballsim/pull/791 (merged 2026-11-30)
- Platform(s) exercised: Linux desktop under Xvfb (Godot 4.7, GLES3), plus headless suites

## Expected

Goal-clip packs store the official's pose each frame and playback applies it
for auto and watched clips. The invented ball offset is gone. Old packs without
the field fall back safely or are redrawn.

## Proof

### Screenshots

A report clip drawn from its own pack, played through the normal viewer. The
yellow-and-black official is on the pitch at the position the pack stores —
inside the box, away from the ball — not glued to a fixed offset beside it.

![the official mid-flight](images/issue-781-official-midflight.png)

![the official at the goal](images/issue-781-official-at-the-goal.png)

Captured with `xvfb-run -a godot --path . --script res://tools/goal_clip_shots.gd`
after `season.advance()` so the clips come from the real report path.

### Logs

Headless suites (goal clips, match-report constraints, seeded fuzz):

```text
Test Results
 Total  Passed  Failed  Skipped  Duration
    90      90       0        0   79.48s
[OK] All 90 test(s) passed.
```

Patch coverage against `origin/main`:

```text
scripts/data/league_clips.gd               3/3    (100%)
scripts/sim/goal/goal_highlight.gd        24/24   (100%)
scripts/sim/goal/goal_vignette.gd          5/5    (100%)
scripts/sim/league/match_report_clips.gd  20/22    (91%)
scripts/view/goal_replay.gd                6/7     (86%)
TOTAL                                     58/61    (95%)
Patch coverage gate: PASS (95% vs 80% required)
```

Registry, plants, oracle:

```text
self-test: the match-report registry, plant, oracle and model shapes were caught
17 predicates, 17 with tiers, 0 deferred
21 plants, 1 controls
```

## Notes

- `GoalHighlight` codec version is now 2 and every captured or drawn frame
  carries `r` (the official's pitch position). `from_snapshots` reads the
  snapshot's `referee.pos`; the auto draw places the official on the engine's
  own trailing rule (12 m behind the ball, 6.5 m to the far side, 3 m inside
  the lines).
- `GoalReplay.apply` sets the match official from the frame and clamps him to
  the pitch; the old `ball + (-9, 7)` lerp is deleted. A pack that carries no
  official leaves the official where he is instead of guessing.
- `LeagueClips.pack` redraws and rewrites a pack it cannot decode, so a save
  written by an older build gets the referee field on first open.
- Formal verification: `C-MATCH-17` is in `data/match_report_constraints.json`
  and the prose mirror at tier A; `MatchReportClips.pack_breaches` walks every
  stored pack frame and reports a frame without an on-pitch official.
- Wiki: [Season · Goal clips](season) and [Officiating](officiating) now say
  the official travels in the pack.
