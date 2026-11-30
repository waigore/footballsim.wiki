# Evidence — issue #779 (container: engine-driven report goal clips)

- Issue: https://github.com/waigore/footballsim/issues/779
- Sub-issues: [#780](https://github.com/waigore/footballsim/issues/780),
  [#781](https://github.com/waigore/footballsim/issues/781),
  [#782](https://github.com/waigore/footballsim/issues/782),
  [#783](https://github.com/waigore/footballsim/issues/783),
  [#784](https://github.com/waigore/footballsim/issues/784)
- PRs: https://github.com/waigore/footballsim/pull/791 (merged),
  https://github.com/waigore/footballsim/pull/794 (merged),
  https://github.com/waigore/footballsim/pull/807 (merged)
- Wiki: [DR-20261130-10](dr-20261130-10), [Season · Goal clips](season)
- Platform(s) exercised: Linux desktop (headless + Xvfb, Godot 4.7, GLES3).

## Expected

An auto report goal is a short **directed MatchEngine run** that always finishes
as the report row (scorer, assist when tagged, minute, penalty, score-after).
The pack is cut from engine ticks, stores the played XI, an engine block and the
official's position and facing per frame (schema v2). Playback binds the pack's
XI and shows the stored official for both auto and watched clips. The vignette
modules are gone. Clip-data invariants C-MATCH-17..24 are registered and checked.

## Proof by sub-issue

| Sub | What proves it |
|-----|----------------|
| #780 | `GoalClipDirector.play` returns a pack ending as the report goal; directed mode, forced finish, penalty restart. `tests/test_goal_highlights.gd` (ends with goal, away mirrored, penalty, assist, referee moves). |
| #781 | v2 frames carry `r = [x, y, fx, fy]`; facing survives round trip; v1 packs still decode and keep the old offset; replay clamps to the match's 3 m inset. |
| #782 | `LeagueClips` draws through the director; cached rows play instantly; first open draws in bounded chunks behind a `◌ LOADING` door; leaving the report cancels and writes nothing. No `goal_vignette` module exists. |
| #783 | [Season · Goal clips](season) and [Officiating](officiating) describe the directed run; [DR-20261130-10](dr-20261130-10) supersedes [DR-20261125-15](dr-20261125-15) and the clip paragraphs of [DR-20261125-16](dr-20261125-16). |
| #784 | C-MATCH-17..24 in `data/match_report_constraints.{json,md}` and `MatchReportClips.pack_checks`; `after_draw` runs in the draw path; seeded fuzz covers the edges. |

## Suites

```text
gd-tools test tests/test_goal_highlights.gd \
              tests/test_match_report_constraints.gd \
              tests/test_match_report_fuzz.gd
 Total  Passed  Failed  Skipped  Duration
    95      95       0        0   30.80s
[OK] All 95 test(s) passed.
```

Registry and ownership parity:

```text
python3 tools/check_match_report_constraints.py --check
  → 24 predicates, 24 with tiers, 0 deferred
python3 tools/check_match_report_constraints.py --plants
  → 21 plants, 1 control, 2 alloy maps
python3 tools/check_constraints_all.py --check
  → 10 registries, 122 facts, 0 pending
```

## First-open cost

`GoalClipDirector.play` (the whole directed run) measured headless on this Linux
desktop over eight synthetic report rows (same XI, varying minute and seed):

```text
SAMPLE goal=0 ms=291.33 frames=121
SAMPLE goal=1 ms=247.15 frames=121
SAMPLE goal=4 ms=256.82 frames=121
SAMPLE goal=7 ms=260.45 frames=121
SUMMARY mean_ms=265.96 worst_ms=293.50 n=8
```

The run is 600 ticks sampled to 121 frames. On the report path this work is
split 60 ticks per painted frame (ten slices), so the loading indicator keeps
painting while the sim finishes.

**Android device measurement — #818.** No `adb` binary, emulator image or
attached device exists in this environment, so the "one Android device" half of
#782's cost acceptance was split out to
[#818](https://github.com/waigore/footballsim/issues/818). The desktop figure
above is recorded; #818 carries the mobile capture and any chunk tightening.

## Screenshots

A report clip drawn from its own pack, played through the normal viewer, with
the official at the stored position (not glued to the ball):

![the official mid-flight](images/issue-781-official-midflight.png)

![the official at the goal](images/issue-781-official-at-the-goal.png)

## Notes

- The auto clip is still **not** the match that happened: scoreline and minute
  are imposed and fatigue, tactics, substitution windows and table state are not
  simulated. Attributes, formation and the XI do ride along.
- Watched packs store the same v2 frame schema; `GoalHighlight.from_snapshots`
  copies `r` from each snapshot.
