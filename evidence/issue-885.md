# Evidence — issue #885

- Issue: https://github.com/waigore/footballsim/issues/885
- PRs: #892 (re-enactment, merged), #912 (review revision, merged), #920 (coverage-header list, merged)
- Platform(s) exercised: headless native (macOS arm64) suite + smoke; desktop and mobile share the same code path

## Expected

Playing an AUTO goal clip shows the full cast moving under the AI, not only the
scorer (open play and penalty), every drawn pack reaches its goal with the
report's scorer, assist, minute, score after and penalty flag, the same seed
redraws the same clip, no `GoalClipDirector` / `GoalClipDrive` / `PASS_AT` /
`STRIKE_AT` remains, live play and WATCH capture are unchanged, the codec is
`VERSION 3` / `MIN_VERSION 2`, `LeagueClips.cached()` decodes the row it
reports, and the build cost stays inside #818's mobile budget.

## Proof

### Screenshots

Both diagrams are built from the same pack the viewer plays: every body's trail
from the kick to the goal frame, both teams, and the ball (yellow) at the goal
frame. The whole cast moves; the shape converges on the goal.

![seed 1](images/issue-885-seed1.png)

![seed 2](images/issue-885-seed2.png)

The renderer used (`evidence/images/issue-885-render.py`) reads the frame JSON
the harness dumped (`frames`, `goal`, `intent`); it is reproducible.

The league hub is the surface where the report's ▶ opens the AUTO clip. Shot at
1600x900 desktop with `tools/ux_desktop_shots.gd`; the change here is the
clip the ▶ plays (engine-driven frames), not this chrome.

![league hub 1600x900](images/issue-885-league-hub.png)

### Oracle result (`MatchReportClips.pack_checks`)

```text
seed=1  intent states=["build","advance","deliver","finish"]  breaches=[]
seed=2  intent states=["advance","deliver","finish"]            breaches=[]
seed=3  intent states=["advance","deliver","finish"]            breaches=[]
```

A 30-seed sweep (open play, away goals, penalties) returned `BAD=0 / 30` — every
drawn pack reached its goal on the report's actors (`C-MATCH-26`) with the whole
cast moving (`C-MATCH-25`).

### Suites

```text
tests/test_goal_highlights.gd            All 46 tests passed
tests/test_match_report_constraints.gd   All 40 tests passed
tests/test_constraint_registry.gd        All 10 tests passed
tests/test_match_ai_choices.gd           All 11 tests passed
engine/laws/finishing/kicking/offside/shapes   All 110 tests passed
impacted sweep (parallel 4)              665 passed (test_match_mode skip)
tools/e2e_smoke.gd                       SMOKE OK seed=1000 (watched fixture byte-identical)
python3 tools/check_constraints_all.py --check --strict   14 registries, 164 facts, 0 pending
```

## Review revision (#912)

Two defects raised after #892 are fixed and covered:

- **Watched clips stay undrawn.** The play path used `begin_build` for any row
  `cached()` could not decode, so a watched goal whose stored clip no longer
  decoded was rebuilt as an AUTO re-enactment. `begin_build` and `finish_build`
  now refuse rows whose `source` is not `auto`, matching `pack()`.
  `tests/test_goal_highlights.gd` asserts a retired watch row starts and
  finishes no build, and that a stale auto row still rebuilds.
- **Last-second motion is proved at 0.08 m.** `C-MATCH-25` requires
  `ceil(0.36n)` bodies to step 0.08 m in the last second. The oracle counted a
  single 0.02 m frame drift; it now takes the widest step across the final
  second (12 frames at 12 fps) and requires 0.08 m. A pack drifting under 8 cm
  trips the oracle in `tests/test_goal_highlights.gd`.

Impacted tier-1 suites after the revision: 183 passed, 0 failed. Patch coverage
14/16 changed points (88%), gate held at 80%.

## Coverage-header revision (#920)

The #892 deletion left `tests/test_coverage_branch_headers.gd` opening the three
removed scripts (`goal_clip_director`, `goal_clip_cast`, `goal_clip_drive`) and
asserting they load, so a full run failed. The list now names the scripts that
replaced them — `goal_clip_build.gd`, `goal_highlight.gd`, `goal_intent.gd` — and
the blank-line check under a branch header is unchanged.

```text
tests/test_coverage_branch_headers.gd      1 passed (was 1 failing)
tests/test_goal_highlights.gd             47 passed
tests/test_match_report_constraints.gd + tests/test_impact_map.gd   53 passed
e2e-smoke                                 pass (watched fixture byte-identical)
```

## Notes

- `C-MATCH-25` (motion) and `C-MATCH-26` (inevitability) are proven at tier A in
  `tests/test_goal_highlights.gd`, including negative cases (a frozen cast and a
  pack without its goal both trip the oracle).
- The one pre-existing failure `test_match_mode.test_skip_runs_the_match_on_to_the_next_whistle`
  reproduces on a clean `main` checkout and is unrelated to this change.
- Wiki SoT: [Season](season) goal-clips section and [DR-20261201-10](dr-20261201-10).
