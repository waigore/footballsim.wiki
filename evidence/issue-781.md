# Evidence — issue #781 (codec and replay store and apply the referee)

- Issue: https://github.com/waigore/footballsim/issues/781
- Parent: [#779](https://github.com/waigore/footballsim/issues/779)
- PRs: https://github.com/waigore/footballsim/pull/791 (merged, first pass),
  https://github.com/waigore/footballsim/pull/794 (merged, revision: facing,
  v1 fallback, match-like clamp)
- Platform(s) exercised: Linux desktop under Xvfb (Godot 4.7, GLES3), plus
  headless suites.

## Expected

Goal-clip packs store the official's pose each frame and playback applies it for
auto and watched clips. The invented ball offset is gone. Old packs still play.

## What the revision fixed

The first pass (#791) stored position only, rejected non-v2, redrew old rows and
clamped to the full pitch. The revision (#794) landed the reviewed contract:

- Frame schema **v2** adds `r = [x, y, fx, fy]` (position + facing). `unpack`
  accepts v1 and v2 and rejects newer; `blend` lerps facing too.
- A **v1** frame (no `r`) keeps the old `ball + (-9, 7)` offset and is **not
  redrawn**, so a watched capture is never silently replaced.
- `MatchEngine.to_dict/from_dict` round-trip the referee's `facing`.
- `GoalReplay.open` builds from the pack's stored XI, so every key binds.
- `GoalReplay.apply` clamps the stored official to the match's 3 m inset
  (`MatchEngine.OFFICIAL_MARGIN`), not the full pitch.

## Proof

```text
tests/test_goal_highlights.gd
  test_a_v1_pack_still_decodes_without_a_referee            PASS
  test_the_referee_facing_survives_the_round_trip           PASS
  test_the_clip_oracle_names_the_engine_block_and_referee   PASS
  test_the_clip_oracle_... (v1 frame carries no referee field) PASS
```

Screenshots — the official is on the pitch where the pack stores him:

![the official mid-flight](images/issue-781-official-midflight.png)

![the official at the goal](images/issue-781-official-at-the-goal.png)

Captured with `xvfb-run -a godot --path . --script res://tools/goal_clip_shots.gd`
after `season.advance()`, so the clips come from the real report path.

## Suites

```text
gd-tools test tests/test_goal_highlights.gd \
              tests/test_match_report_constraints.gd \
              tests/test_match_report_fuzz.gd
 Total  Passed  Failed  Skipped  Duration
    95      95       0        0   30.80s
[OK] All 95 test(s) passed.
```

Registry: C-MATCH-20 (every v2 frame has an on-pitch official with facing) is
listed in `data/match_report_constraints.json` and the prose mirror at tiers
A, B, and `MatchReportClips.pack_checks` walks every pack frame.
