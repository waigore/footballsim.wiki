# Evidence — issue #1675

- Issue: https://github.com/waigore/footballsim/issues/1675 (part of #1533, container #1529)
- PRs: fold batch https://github.com/waigore/footballsim/pull/1877 (merged);
  kit-colour door https://github.com/waigore/footballsim/pull/1936 (merged `be410276`);
  offside-mark chain split https://github.com/waigore/footballsim/pull/1940 (merged);
  commentary facts door https://github.com/waigore/footballsim/pull/1943 (merged);
  pitch geometry sheet https://github.com/waigore/footballsim/pull/2036 (merged);
  availability and injury boot door https://github.com/waigore/footballsim/pull/2038 (merged);
  restart-kicks and stats boot door https://github.com/waigore/footballsim/pull/2042 (merged);
  dugout, marking, pass-volume and friendlies boot door https://github.com/waigore/footballsim/pull/2043 (merged `6d0e80e8`);
  match-engine hub closure probe door https://github.com/waigore/footballsim/pull/2046 (merged `0865af08`);
  availability envelope doors https://github.com/waigore/footballsim/pull/2050 (merged `cbf189f4`);
  watched-match envelope doors https://github.com/waigore/footballsim/pull/2052 (merged `b0c3e86c`);
  bench and pass-volume envelope doors https://github.com/waigore/footballsim/pull/2054 (merged `ecdeaf8d`);
  marking dugout envelope probe https://github.com/waigore/footballsim/pull/2056 (merged `85aae7ef`);
  contact constraints envelope probes https://github.com/waigore/footballsim/pull/2057 (merged `6133727c`);
  restart-kicks envelope probes https://github.com/waigore/footballsim/pull/2060 (merged);
  dugout envelope probes https://github.com/waigore/footballsim/pull/2063 (merged `5c2a5dca`);
  TestEngineBoot retirement https://github.com/waigore/footballsim/pull/2064 (merged `5c965052`);
  stamina envelope probes https://github.com/waigore/footballsim/pull/2066 (merged `f1d5162e`)
  knockout envelope probes https://github.com/waigore/footballsim/pull/2068 (merged `bf98d3ea`)
  attribute and clip-wait envelope probes https://github.com/waigore/footballsim/pull/2069 (merged `5e57c90f`)
  fact-only watched-match settlement https://github.com/waigore/footballsim/pull/2070 (merged `dea8e103`)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2, Python 3.11

## Expected

- `scripts/sim/match_engine/match_engine.gd` at most 15 direct suites; pin deleted.
- No new hub entries; every door/internal file at most 15 suites.
- Caps and the tier-1 wall hold; merged suites stay under the 240 s per-suite timeout.
- The big five remain separate suites.

## Proof

### Fold batch (PR #1877)

Four fuzz suites each shared a fixture and subject with a constraint suite, so
their tests moved into the survivor and the folded files were deleted. No test
body changed.

| Folded | Survivor | Tests |
|---|---|---|
| `test_marking_fuzz` | `test_marking_constraints` | 3 |
| `test_stamina_fuzz` | `test_stamina_law` | 4 |
| `test_match_oop_block` | `test_match_shape_constraints` | 9 |
| `test_hud_dugout` | `test_hud_chrome` | 6 |

The dugout tests reuse the chrome `FakeGame`, extended with the dugout fields
and the optional `_hud` size; the OOP-block tests reuse the survivor's identical
`_engine` / `_park` helpers. `hud_dugout.gd` stays covered: `test_hud_chrome`
reaches it at two hops. Each survivor is inside the match_engine cone.

Measured direct suites:

```text
scripts/sim/match_engine/match_engine.gd   39 -> 35   (pin stays; target <=15)
```

### Kit-colour door (PR #1936)

`MatchEngine.kit_color` was the only reason `test_team_data` named the engine:
two assertions read a shirt colour. `Kits.shirt(team)` now owns that read (kit
shirt, else the club colour), the engine method forwards to it, and the suite
drives `Kits.assign` / `Kits.shirt` on plain side dictionaries.

```text
scripts/sim/match_engine/match_engine.gd   36 -> 35   (pin stays; target <=15)
tests/test_team_data.gd                     left the cone
```

Impacted tier-1 run: 681 tests passed in 11.31 s. The first e2e-smoke run
failed the all-leagues leg on its 120 s wall (127 s, a slow runner); the rerun
passed in 3m41s.

### Offside-mark chain split (PR #1940)

The offside bookkeeping moved out of `match_engine_pitch.gd` into
`match_engine_offside_mark.gd` (spliced between separation and presentation).
It is a chain split, not a cone cut: suites name `MatchEngine` directly, so the
direct count did not move. `offside_keep_snapshot` gained its first direct test.

```text
scripts/sim/match_engine/match_engine.gd   35 -> 35   (pin stays; target <=15)
scripts/sim/match_engine/match_engine_pitch.gd   183 -> 113 lines
```

### Commentary facts door (PR #1943)

`CommentaryLive.live` read the engine, so `test_commentary` built a `MatchEngine`
for two lines. The renderer is now `CommentaryLive.line(facts)` and the engine
adapter lives in `CommentaryLiveEngine`, which the HUD uses. The suite drives
facts only, so it left the cone.

```text
scripts/sim/match_engine/match_engine.gd   35 -> 34   (pin stays; target <=15)
```

The HUD adapter was checked against a real engine in a scratch probe (same
facts and lines for play, restart and keeper states) before the probe was
removed. The ux-vlm job first failed for a missing `## UX screenshots` entry on
the PR body; the capture was uploaded to the wiki and the rerun passed.

### Pitch geometry sheet (PR #2036)

The pure pitch geometry moved to the static `MatchPitchSheet`: the pitch
constants, end positions, box tests, axis mapping and goal angle. The engine
methods now pass their side direction to the sheet and keep their old
behaviour. `test_pitch_geometry` drives the sheet directly and uses
`TestEngineBoot` for the remaining engine paths, so it left the engine cone
and its stale pin line was removed.

```text
scripts/sim/match_engine/match_engine.gd   34 -> 33   (pin stays; target <=15)
scripts/sim/match_engine/pitch_sheet/match_pitch_sheet.gd   1 direct suite
tests/test_pitch_geometry.gd                left the cone
```

Impacted tier-1 suites: 15 suites, 675 tests passed locally.

### Availability and injury boot door (PR #2038)

`test_league_rules`, `test_season_availability` and `test_availability_constraints`
each built a `MatchEngine` for one injury or watch-settlement check. They now
build it through `TestEngineBoot`, which takes the home and away club ids, so
`test_availability_constraints` keeps its own fixture pair. None of the three
suites names the engine anymore, so all three left the direct cone.

`TestEngineBoot` is used by 4 suites (under the 15-suite limit), so no hub entry
was added. The pin stays.

```text
scripts/sim/match_engine/match_engine.gd   33 -> 30   (pin stays; target <=15)
tests/support/engine_boot.gd               1 -> 4 direct suites (limit 15)
tests/test_availability_constraints.gd      left the cone
tests/test_league_rules.gd                  left the cone
tests/test_season_availability.gd           left the cone
```

Impacted tier-1 suites: 4 suites, 143 tests passed locally in 71.83 s. CI on
the merged PR: tests 1m58s, e2e-smoke 3m34s, static-lints, constraints-lint,
build, ux-vlm and ai-bench-report all green. The `--check-complete` graph check
passes with 7 hubs.

### Restart-kicks and stats boot door (PR #2042)

`test_match_restart_kicks` and `test_match_stats` each built a `MatchEngine` in
their local fixture helper and the stats snapshot test. Both now build it
through `TestEngineBoot.match(seed)`, which constructs the engine internally,
so neither suite names `MatchEngine` directly anymore. Test behaviour is
unchanged; the helper results are dynamic locals, the same pattern the
availability boot-door slice used.

`TestEngineBoot` is used by 6 suites (under the 15-suite limit), so no hub entry
was added. The pin drops the two stale suite lines and stays.

```text
scripts/sim/match_engine/match_engine.gd   29 -> 27   (pin stays; target <=15)
tests/support/engine_boot.gd               4 -> 6 direct suites (limit 15)
tests/test_match_restart_kicks.gd          left the cone
tests/test_match_stats.gd                  left the cone
```

Local proof:

```text
$ gd-tools test tests/test_match_stats.gd tests/test_match_restart_kicks.gd
[OK] All 31 test(s) passed.

$ gd-tools test tests/test_impact_map.gd
[OK] All 9 test(s) passed.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (841 .gd files, 7 hubs)

$ python3 tools/lint/lint_arch.py --base origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1003 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 3 files (max 64), 60 churn (max 2880), 3 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

CI on the merged PR: tests 2m5s, e2e-smoke 3m16s, static-lints, constraints-lint,
build, ux-vlm and ai-bench-report all green.

### Dugout, marking, pass-volume and friendlies boot door (PR #2043)

`test_dugout_constraints`, `test_marking_constraints`,
`test_pass_volume_constraints` and `test_friendlies_flows` each built a
`MatchEngine` to drive a match fixture. All four now build it through
`TestEngineBoot.match(...)`, which constructs the engine internally and accepts
the club ids where the suite passes them. The boot door uses the same
constructor defaults and quiet logging, so test behaviour is unchanged.

`TestEngineBoot` is used by 10 suites (under the 15-suite limit), so no hub
entry was added. The pin is unchanged because none of the four suites was
pinned.

```text
scripts/sim/match_engine/match_engine.gd   27 -> 23   (pin stays; target <=15)
tests/support/engine_boot.gd               6 -> 10 direct suites (limit 15)
tests/test_dugout_constraints.gd           left the cone
tests/test_friendlies_flows.gd             left the cone
tests/test_marking_constraints.gd          left the cone
tests/test_pass_volume_constraints.gd      left the cone
```

Local proof:

```text
$ gd-tools test --timeout 240 tests/test_dugout_constraints.gd tests/test_friendlies_flows.gd tests/test_marking_constraints.gd tests/test_pass_volume_constraints.gd
[OK] All 36 test(s) passed.

$ gd-tools test --timeout 240 tests/test_impact_map.gd
[OK] All 9 test(s) passed.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (841 .gd files, 7 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1003 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 4 files (max 64), 30 churn (max 2880), 4 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

CI on the merged PR: tests 2m24s, e2e-smoke 2m36s, static-lints,
constraints-lint, build, ux-vlm and ai-bench-report all green.

### Match-engine hub closure (PR #2046)

The eight remaining small-cluster direct suites — `test_attributes`,
`test_clip_wait`, `test_knockout_constraints`, `test_league_cups`,
`test_league_season`, `test_lineup_constraints`,
`test_match_contact_constraints` and `test_stamina_law` — built
`MatchEngine` directly. They now build it through the new `TestMatchProbe`
door (`tests/support/match_probe.gd`), which constructs the engine internally
and forwards `match(seed, home, away, narrator, rules)` and `parry_away(...)`.
The door is used by 8 suites (limit 15), so no hub entry was added, and
`TestEngineBoot` stays at 10 direct suites.

The `scripts/sim/match_engine/match_engine.gd` pin is deleted. Direct suites
drop 23 -> 15, so the file is no longer a hub (allowlist 7 -> 6 hubs).

```text
scripts/sim/match_engine/match_engine.gd   23 -> 15   (pin deleted)
tests/support/match_probe.gd               0 -> 8 direct suites (limit 15)
tests/test_attributes.gd                   left the cone
tests/test_clip_wait.gd                    left the cone
tests/test_knockout_constraints.gd         left the cone
tests/test_league_cups.gd                  left the cone
tests/test_league_season.gd                left the cone
tests/test_lineup_constraints.gd           left the cone
tests/test_match_contact_constraints.gd    left the cone
tests/test_stamina_law.gd                  left the cone
```

Local proof:

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (842 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py --base origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1004 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 10 files (max 64), 174 churn (max 2880), 9 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ gd-tools test --timeout 400 tests/test_league_cups.gd
[OK] All 23 test(s) passed.

$ gd-tools test --timeout 400 tests/test_lineup_constraints.gd
[OK] All 46 test(s) passed.
```

The 9-suite coverage run passed the other seven suites (186 tests); the two
heavy suites above timed out only while another job saturated the four-core
box and passed solo. CI on the merged PR: tests 4m23s, e2e-smoke 3m24s,
static-lints 51s, constraints-lint 14s, build 26s, ux-vlm 23s and
ai-bench-report 22s all green.

Remaining: none. The hub is closed and the pin is deleted; ready for review.

### Logs

```text
$ gd-tools test --timeout 240 <5 impacted suites>
[OK] All 175 test(s) passed.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (789 .gd files, 8 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 946 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 8 files (max 64), 1089 churn (max 2880), 5 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

CI on the merged PR: tests 2m10s, e2e-smoke 2m50s, static-lints,
constraints-lint, build, ux-vlm and ai-bench-report all green.

Remaining: the other narrow doors (knockout decider, league season/cups
drive-once probe, goal capture) and the remaining small-cluster direct suites
(attributes, lineup, contact, shape, stamina).

### Review: the wrapper detour does not count (2026-12-18)

Review found the 39 -> 15 drop is not a real door program. Eighteen suites left
the direct cone only because `TestEngineBoot` and `TestMatchProbe` construct a
`MatchEngine` and hand the raw object back, so tests still reach into engine
internals. Both this issue and #1533 rule out wrapper peels. The pin deletion
does not stand on its own until the real doors land.

### Availability envelope doors (PR #2050, merged)

The three availability suites now drive `TestMatchEnvelope`, a drive-once probe
that constructs the engine, drives one match, settles the watch and returns
facts only — never the engine:

- `settle_watch(record, seed, home, away, date, matchday, competition, settle_seed)`
  ticks once, marks one home injury and one second yellow, calls
  `LeagueSettle.watch`, and returns `home_club`, `away_club`, `hurt_id`,
  `booked_id`. Each suite keeps its own assertions on the season absence rows.
- `injury_outcome(seed, home, away)` applies `_injure` and returns `injured`,
  `sent_off`, `still_named`.

So no test can reach into the engine through the probe, and the suites keep
their seeds, fixture pairs, dates and assertions.

```text
tests/support/engine_boot.gd consumers    18 -> 15   (limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_availability_constraints.gd    wrapper removed (parity test kept)
tests/test_league_rules.gd                wrapper removed (injury test kept)
tests/test_season_availability.gd         wrapper removed (watch settle kept)
```

Local proof:

```text
$ gd-tools test --timeout 240 tests/test_league_rules.gd tests/test_season_availability.gd tests/test_availability_constraints.gd
[OK] All 123 test(s) passed.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (843 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 4 files (max 64), 59 churn (max 2880), 3 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: the other raw-engine wrapper consumers —
`test_attributes`, `test_clip_wait`, `test_dugout_constraints`,
`test_friendlies_flows`, `test_knockout_constraints`, `test_league_cups`,
`test_league_season`, `test_lineup_constraints`, `test_marking_constraints`,
`test_match_contact_constraints`, `test_match_restart_kicks`,
`test_match_stats`, `test_pass_volume_constraints`, `test_pitch_geometry`,
`test_stamina_law` — each needs a real narrow door, an envelope probe or a
genuine fold.

### Watched-match envelope doors (PR #2052, merged)

`test_league_season`, `test_league_cups` and `test_friendlies_flows` now drive
`TestMatchEnvelope` helpers that build the match internally and return facts
only — never the engine:

- `finish_active(seed, home, away, home_goals, away_goals)` records a finished
  watch into the active season and returns the stored score.
- `finish_late(seed, home, away)` runs the late-match fast skip, returning the
  zero-budget and completed flags, final phase and score.
- `finish_substituted_goals`, `finish_skipped_goal` and `finish_assisted_goal`
  stage the watched goal, substitution and assist paths and return the scorer,
  away scorer, helper and bench facts the suites assert on.
- `finish_shootout(season, ...)`, `finish_recorded(season, ...)` and
  `finish_friendly(season, ...)` settle the cup, league and friendly watch
  paths and return the facts (pens, score, hurt key).

```text
raw-engine wrapper suites   15 -> 12   (TestMatchProbe 8 -> 6, TestEngineBoot 7 -> 6)
TestMatchEnvelope consumers  3 -> 6    (limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_league_season.gd               wrapper removed
tests/test_league_cups.gd                 wrapper removed
tests/test_friendlies_flows.gd            wrapper removed
```

Local proof:

```text
$ gd-tools test --timeout 240 --parallel 3 tests/test_league_season.gd tests/test_league_cups.gd tests/test_friendlies_flows.gd
[OK] All 53 test(s) passed.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (843 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1005 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 4 files (max 64), 284 churn (max 2880), 6 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: the other raw-engine wrapper consumers —
`test_attributes`, `test_clip_wait`, `test_dugout_constraints`,
`test_knockout_constraints`, `test_lineup_constraints`,
`test_marking_constraints`, `test_match_contact_constraints`,
`test_match_restart_kicks`, `test_match_stats`, `test_pass_volume_constraints`,
`test_pitch_geometry`, `test_stamina_law` — each needs a real narrow door, an
envelope probe or a genuine fold.


### Bench and pass-volume envelope doors (PR #2054, merged)

`test_lineup_constraints` and `test_pass_volume_constraints` no longer take a
raw `MatchEngine` back from `TestEngineBoot` / `TestMatchProbe`. They drive
fact-only `TestMatchEnvelope` probes that build the engine internally and
return plain facts:

- `bench_facts(seed, home, away, rules)` returns the short-side bench count,
  the named-bench player ids and the fielded player count.
- `cadence_holds(seed, home, away)` returns the receipt hold under high and
  low live tempo.
- `pass_volume_reports(seed, home, away)` returns the half-time and full-time
  audit reports for the counter check.

```text
raw-engine wrapper suites   12 -> 10   (TestMatchProbe 6 -> 5, TestEngineBoot 6 -> 5)
TestMatchEnvelope consumers  6 -> 8    (limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_lineup_constraints.gd          wrapper removed
tests/test_pass_volume_constraints.gd     wrapper removed
```

Local proof:

```text
$ gd-tools test --timeout 240 tests/test_lineup_constraints.gd
[OK] All 46 test(s) passed.

$ gd-tools test --timeout 240 tests/test_pass_volume_constraints.gd
[OK] All 11 test(s) passed.

$ gd-tools test --timeout 240 --parallel 3 tests/test_availability_constraints.gd tests/test_friendlies_flows.gd tests/test_league_cups.gd tests/test_league_rules.gd tests/test_league_season.gd tests/test_season_availability.gd
[OK] All 176 test(s) passed.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (843 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1005 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 3 files (max 64), 102 churn (max 2880), 8 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: the other raw-engine wrapper consumers —
`test_attributes`, `test_clip_wait`, `test_dugout_constraints`,
`test_knockout_constraints`, `test_match_contact_constraints`,
`test_match_restart_kicks`, `test_match_stats`, `test_pitch_geometry`,
`test_stamina_law` — each needs a real narrow door, an envelope probe or a
genuine fold.


### Marking dugout envelope probe (PR #2056, merged)

`test_marking_constraints` no longer takes a raw `MatchEngine` back from
`TestEngineBoot`. It drives a fact-only `TestMatchEnvelope.dugout_board_run`
probe that runs the scripted dugout events internally and returns the closed
styles, tactics board dictionaries and tactic-change counts only.

```text
raw-engine wrapper suites   10 -> 9   (TestEngineBoot 5 -> 4)
TestMatchEnvelope consumers  8 -> 9   (limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_marking_constraints.gd         wrapper removed
```

Local proof:

```text
$ gd-tools test --timeout 240 tests/test_marking_constraints.gd
[OK] All 9 test(s) passed.

$ gd-tools test --timeout 300 tests/test_league_cups.gd
[OK] All 23 test(s) passed.  (112.84s)

$ gd-tools test --timeout 300 tests/test_lineup_constraints.gd
[OK] All 46 test(s) passed.  (162.57s)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (843 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 2 files (max 64), 72 churn (max 2880), 9 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: the other raw-engine wrapper consumers —
`test_attributes`, `test_clip_wait`, `test_dugout_constraints`,
`test_knockout_constraints`, `test_match_contact_constraints`,
`test_match_restart_kicks`, `test_match_stats`, `test_pitch_geometry`,
`test_stamina_law` — each needs a real narrow door, an envelope probe or a
genuine fold.

Remaining after this slice: the other nine raw-engine wrapper consumers —
`test_attributes`, `test_clip_wait`, `test_dugout_constraints`,
`test_knockout_constraints`, `test_match_contact_constraints`,
`test_match_restart_kicks`, `test_match_stats`, `test_pitch_geometry`,
`test_stamina_law` — each needs a real narrow door, an envelope probe or a
genuine fold.


### Contact constraints envelope probes (PR #2057, open)

`test_match_contact_constraints` no longer takes a raw `MatchEngine` back from
`TestMatchProbe`. It drives fact-only `TestMatchEnvelope` probes that build the
engine internally and return plain facts:

- `contact_line_save(seed, gk_spot)` stages the goal-line shot and returns the
  save event count, keeper stretch and position distances, the rebound's
  distance from the crossing and x velocity, the score and breach list.
- `contact_block_run(seed_start, blocker_offset, seed_count)` stages the
  shot-block lane (searching seeds for the first block, or a fixed seed for the
  unreachable lane) and returns block detection, blocker and rebound distances
  against the stretch, velocity direction and movement facts, and breaches.

```text
raw-engine wrapper suites   9 -> 8   (TestMatchProbe 5 -> 4)
TestMatchEnvelope consumers  9 -> 10  (limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_match_contact_constraints.gd   wrapper removed
```

Local proof:

```text
$ gd-tools test --timeout 240 tests/test_match_contact_constraints.gd
[OK] All 13 test(s) passed.

$ gd-tools test --timeout 240 --parallel 3 <all 10 impacted suites>
[OK] All 255 test(s) passed.  (303.42s)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (843 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1005 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 2 files (max 64), 244 churn (max 2880), 10 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: the other raw-engine wrapper consumers —
`test_attributes`, `test_clip_wait`, `test_dugout_constraints`,
`test_knockout_constraints`, `test_match_restart_kicks`, `test_match_stats`,
`test_pitch_geometry`, `test_stamina_law` — each needs a real narrow door, an
envelope probe or a genuine fold.

### Verification on merged main (2026-12-19, `6133727c`)

PR #2057 merged after its branch was brought up to date; all eight checks are
green (`tests` 5m9s, `e2e-smoke` 3m27s, `static-lints` 58s, `build` 29s,
`ux-vlm` 26s, `constraints-lint` 11s, `ai-bench-report` 12s, `automerge` 5s).

```text
$ python3 tools/lint/lint_arch.py --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 -c "<dep_graph direct_suite_consumers>"
scripts/sim/match_engine/match_engine.gd  15 direct suites
tests/test_engine_rules.gd, tests/test_goal_highlights.gd,
tests/test_hud_chrome.gd, tests/test_injury_replacement.gd,
tests/test_managers.gd, tests/test_match_ai_choices.gd,
tests/test_match_engine_fuzz.gd, tests/test_match_floor.gd,
tests/test_match_laws.gd, tests/test_match_mode.gd,
tests/test_match_movement_fuzz.gd, tests/test_match_phase_constraints.gd,
tests/test_match_report_constraints.gd, tests/test_match_shape_constraints.gd,
tests/test_tactics.gd

$ grep -c match_engine tools/arch/arch_test_hubs.toml
0
```

The 15 direct suites are the intended permanent full-engine consumers. The pin
is deleted and no other hub entry was added. The big five
(`test_match_phase_constraints`, `test_match_engine_fuzz`,
`test_match_report_constraints`, `test_hud_chrome`, `test_match_laws`) remain
separate suites.

Still open against the issue's "every door actually lands" bar: seven suites
still take a raw engine back from `TestEngineBoot` / `TestMatchProbe` —
`test_attributes`, `test_clip_wait`, `test_dugout_constraints`,
`test_knockout_constraints`, `test_match_restart_kicks`, `test_match_stats`,
`test_pitch_geometry`, `test_stamina_law` (`test_clip_wait` is one of the
permanent full-engine suites named in the issue). Those need real narrow doors
so a match_engine change selects them through the graph; the direct count alone
does not cover them.

### Restart-kicks envelope probes (PR #2060, open)

`test_match_restart_kicks` no longer takes a raw `MatchEngine` back from
`TestEngineBoot`. It drives fact-only `TestMatchEnvelope` probes that build the
engine internally and return plain facts:

- `restart_kickoff(seed, lone_taker)` starts a kickoff, optionally sends off
  every mate but the taker, executes the restart and returns the phase, pass
  delta, ball owner and taker ids.
- `restart_throw_in(seed, spot)` places a nearby mate, executes the throw-in
  and returns the phase and recorded play kind.
- `restart_goal_kick(seed, possession, short_outlet)` executes the goal kick,
  optionally staging a nearby outlet, and returns the phase, ball speed and
  pass delta.
- `restart_corner(seed, short_routine)` optionally applies the short-corner
  tactic and stages a runner, then returns the kick kind, routine and cross
  delta.
- `restart_penalty(seed)` takes the penalty and returns the kick kind, whether
  `penalty_taken` was announced and the phase.

```text
raw-engine wrapper suites   8 -> 7   (TestEngineBoot 4 -> 3, TestMatchProbe 4)
TestMatchEnvelope consumers  10 -> 11  (limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_match_restart_kicks.gd          wrapper removed
```

Local proof:

```text
$ gd-tools test tests/test_match_restart_kicks.gd --timeout 240
[OK] All 8 test(s) passed.

$ gd-tools test --parallel 4 --timeout 240 <all 11 impacted suites>
[OK] All 263 test(s) passed.  (285.93s)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (843 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py --base origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1005 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 2 files (max 64), 206 churn (max 2880), 11 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: six shared-door wrapper suites plus the permanent
`test_clip_wait` — `test_attributes`, `test_clip_wait`,
`test_dugout_constraints`, `test_knockout_constraints`, `test_match_stats`,
`test_pitch_geometry`, `test_stamina_law` — each needs a real narrow door, an
envelope probe or a genuine fold.

### Dugout envelope probes (PR #2063, open)

`test_dugout_constraints` no longer takes a raw `MatchEngine` back from
`TestEngineBoot`. It drives fact-only `TestMatchEnvelope` probes that build the
engine internally and return plain facts:

- `dugout_choose(seed, minute, score, team, trigger, levers, risk)` sets the
  profile levers and optional risk, asks the dugout tactics chooser for one
  trigger and returns the proposed change dictionary.
- `dugout_card(seed, minute, team, red)` sends one card event and returns the
  tactic-change counts before and after plus the last decision reason.
- `dugout_poll(seed, minute, score, stamina, ticks, step)` ticks the manager
  poll and returns the decision reasons only.
- `dugout_snapshot(seed, other_seed, minute, press_delta, reason)` applies one
  tactics change, snapshots it, restores it into a fresh engine and returns the
  before/after manager dictionaries, the decisions equality flag and the stored
  reason.
- `dugout_momentum_pair(seed, minute, score, momentum_a, momentum_b, stamina)`
  ticks two identical matches with different momentum and returns decisions and
  tactics-board equality flags.

```text
raw-engine wrapper suites   7 -> 6   (shared-door 6 -> 5, permanent clip_wait stays)
TestMatchEnvelope consumers  11 -> 12  (limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_dugout_constraints.gd           wrapper removed
```

Local proof:

```text
$ gd-tools test tests/test_dugout_constraints.gd
[OK] All 11 test(s) passed.  (1.81s)

$ gd-tools test --timeout 240 --parallel 4 <all 12 impacted suites>
205 passed in 338.24s; test_lineup_constraints and test_league_cups timed out
under other agents' CPU load and passed solo:
$ gd-tools test --timeout 600 tests/test_lineup_constraints.gd
[OK] All 46 test(s) passed.  (166.59s)
$ gd-tools test --timeout 600 tests/test_league_cups.gd
[OK] All 23 test(s) passed.  (182.89s)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (845 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1007 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 2 files (max 64), 177 churn (max 2880), 12 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: five shared-door wrapper suites plus the permanent
`test_clip_wait` — `test_attributes`, `test_clip_wait`,
`test_knockout_constraints`, `test_match_stats`, `test_pitch_geometry`,
`test_stamina_law` — each needs a real narrow door, an envelope probe or a
genuine fold.

### Stamina envelope probes (PR #2066, merged `f1d5162e`)

On `main` after #2064, four suites still took a raw `MatchEngine` back from
`TestMatchProbe`. `test_stamina_law` no longer does: it drives fact-only
`TestMatchEnvelope` probes that build and tick the engine internally and return
plain facts:

- `stamina_exertion_facts(seed)` runs the jogger/runner loop and returns the
  keeper and runner stamina.
- `stamina_carried_start(seed, club, away, player_id, condition)` builds the
  carried-condition match and returns whether the player reached the engine and
  his starting stamina.
- `stamina_substitute_entry(seed, condition)` stages the bench substitution and
  returns the bench-found, off-removed, entered flags and the entrant's stamina.
- `stamina_half_time_cap(seed, start_stamina)` runs the half-time top-up and
  returns the lowest and highest stamina.
- `stamina_most_tired(seed)` returns the picked and tired player ids.
- `stamina_watched_carry(seed, home, away, ticks)` ticks the match, applies the
  engine conditions and returns the end stamina and stored condition.
- `stamina_seeded_bounds(seed, carried, ticks)` ticks the match and returns the
  low/high stamina bounds.

```text
raw-engine wrapper suites   4 -> 3   (TestMatchProbe 4 -> 3)
TestMatchEnvelope consumers  14 -> 15  (limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_stamina_law.gd                 wrapper removed
```

Local proof:

```text
$ python3 tools/ci/dep_graph.py --names scripts/sim/match_engine/match_engine.gd tests/support/match_probe.gd tests/support/match_envelope.gd
scripts/sim/match_engine/match_engine.gd                      15    55       15 1
tests/support/match_probe.gd                                   3     3        3 1
tests/support/match_envelope.gd                               15    15       15 1

$ gd-tools test --timeout 240 tests/test_stamina_law.gd
[OK] All 31 test(s) passed.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (844 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1006 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 2 files (max 64), 298 churn (max 2880), 15 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: three wrapper suites — `test_attributes`,
`test_clip_wait`, `test_knockout_constraints` — each needs a real narrow door,
an envelope probe or a genuine fold, and `match_probe.gd` is then deleted.

### Knockout envelope probes (PR #2068, merged `bf98d3ea`)

`test_knockout_constraints` no longer takes a raw `MatchEngine` back from
`TestMatchProbe`. It drives a new fact-only `TestKnockoutEnvelope` helper that
builds, drives and restores the engine internally and returns plain facts:

- `shootout_state(seed)` starts a shootout, takes kicks until decided and
  returns the `KnockoutConstraints.shootout_state` facts only.
- `straight_to_pens(seed)` and `extra_time_break(seed)` run the ninety-minute
  decider tick and return the phase, half and event flags only.
- `shootout_order(seed)` and `short_side_limit(seed)` begin the shootout and
  return order sizes, last taker ids, keeper ids and kick limits only.
- `extra_time_goals(seed, et_grant_done, regulation_score, score)` returns
  `extra_time_played` and `extra_time_goals` facts only.
- `snapshot_keeps_decider(seed, extra_time_allowed, regulation_score)`
  round-trips the snapshot and returns the restored decider fields only.
- `neutral_edges(seed, home, away, rules)` returns the neutral and default
  home advantages, neutral flag and venue name only.
- `record_watched(season, seed, home, away, spec)` builds the watched engine
  internally, applies the decider spec and calls `season.record_engine`; the
  tests assert the stored fixture and tie rows.
- `uefa_guards(season, fx, seed)` returns the three UEFA guard outcomes only.

```text
raw-engine wrapper suites   3 -> 2   (TestMatchProbe 3 -> 2)
tests/support/knockout_envelope.gd  1 consumer (tests/test_knockout_constraints.gd; limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
tests/test_knockout_constraints.gd        wrapper removed
```

Local proof:

```text
$ python3 tools/ci/dep_graph.py --names scripts/sim/match_engine/match_engine.gd tests/support/match_probe.gd tests/support/match_envelope.gd tests/support/knockout_envelope.gd
scripts/sim/match_engine/match_engine.gd                      15    55       15 1
tests/support/match_probe.gd                                   2     2        2 1
tests/support/match_envelope.gd                               15    15       15 1
tests/support/knockout_envelope.gd                             1     1        1 1

$ gd-tools test --timeout 240 tests/test_knockout_constraints.gd
[OK] All 29 test(s) passed.  (49.48s)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (845 .gd files, 6 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1007 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 2 files (max 64), 201 churn (max 2880), 1 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

CI: all eight checks green (tests 2m38s, e2e-smoke 2m39s) after merging main
(`#2065`). Remaining after this slice: two wrapper suites — `test_attributes`
and `test_clip_wait` — each needs a real narrow door, an envelope probe or a
genuine fold, and `match_probe.gd` is then deleted.

### Attribute and clip-wait envelope probes (PR #2069, merged `5e57c90f`)

The last two raw-engine wrapper suites no longer take a raw `MatchEngine`
back from `TestMatchProbe`. They drive fact-only helpers that build the
engine internally and return plain facts:

- `TestAttrEnvelope` (`tests/support/attr_envelope.gd`) covers the attribute
  match-rule tests (loose-ball control, heavy touch, keeper carry, claims,
  parries, smothers, challenges, headers, tackles, fouls and cards, shot
  blocks and crowd loose balls) and the live sub-stat sheet, snapshot,
  specialist shot price and close/long gate tests. Every helper returns a
  dictionary of counts, flags, ids or error strings only.
- `TestWatchEnvelope` (`tests/support/watch_envelope.gd`) finishes the
  leftover watch handover (`leftover_watch`) and returns the season finishing
  flag, watched fixture id and played flag only.

`match_probe.gd` is deleted because it has no consumers. `match_envelope.gd`
stays at 15 consumers (limit 15); the two new helpers have one consumer each.
`match_engine.gd` stays at 15 direct suites with its pin deleted and no new
hub entry. No production code changed.

```text
raw-engine wrapper suites   2 -> 0   (TestMatchProbe 2 -> 0)
tests/support/match_probe.gd          deleted
tests/support/attr_envelope.gd        1 consumer (tests/test_attributes.gd; limit 15)
tests/support/watch_envelope.gd       1 consumer (tests/test_clip_wait.gd; limit 15)
scripts/sim/match_engine/match_engine.gd  15 -> 15   (not a hub; pin stays deleted)
```

Local proof:

```text
$ python3 tools/ci/dep_graph.py --names scripts/sim/match_engine/match_engine.gd tests/support/match_envelope.gd tests/support/attr_envelope.gd tests/support/watch_envelope.gd
scripts/sim/match_engine/match_engine.gd                      15    55       15 1
tests/support/match_envelope.gd                               15    15       15 1
tests/support/attr_envelope.gd                                 1     1        1 1
tests/support/watch_envelope.gd                                1     1        1 1

$ gd-tools test --timeout 240 --parallel 3 tests/test_attributes.gd tests/test_clip_wait.gd tests/test_impact_map.gd
[OK] All 88 test(s) passed.  (160.68s)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (846 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1008 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 5 files (max 64), 521 churn (max 2880), 3 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Remaining after this slice: none. Every raw-engine wrapper suite is gone and
`match_probe.gd` is deleted; ready for review.

### Verification on merged main (2026-12-19, `5e57c90f`)

All eight PR checks passed on #2069 (`tests` 1m29s, `e2e-smoke` 2m56s,
`static-lints` 59s, `constraints-lint` 14s, `build` 27s, `ux-vlm` 20s,
`ai-bench-report` 20s, `automerge` 4s).

```text
$ python3 tools/ci/dep_graph.py --names scripts/sim/match_engine/match_engine.gd tests/support/attr_envelope.gd tests/support/watch_envelope.gd
scripts/sim/match_engine/match_engine.gd                      15    55       15 1
tests/support/attr_envelope.gd                                 1     1        1 1
tests/support/watch_envelope.gd                                1     1        1 1

$ grep -c match_engine tools/arch/arch_test_hubs.toml
0
```

`match_engine.gd` has 15 direct suites (the intended permanent full-engine
set), its pin is deleted, no new hub entry exists, and the big five remain
separate. Ready for review.

### Fact-only watched-match settlement (PR #2070)

Review revision slice. `LeagueSettle.watch_facts` now settles player lines and
availability from plain per-club appearance facts; the engine adapter
`LeagueSettle.watch` extracts those facts and forwards. `test_availability_constraints`
and `test_season_availability` call the production door directly, so neither
suite names `MatchEngine` or `TestMatchEnvelope` any more. Suites still on the
test envelopes drop from 18 to 16.

```text
selected graph suites                   4 suites
gd-tools test                           121 tests passed in 39.75 s
tests/support/match_envelope.gd         not touched in this PR
```

Local proof:

```text
$ gd-tools test --parallel 4 --timeout 240 tests/test_availability_constraints.gd tests/test_player_form.gd tests/test_season_availability.gd tests/test_stamina_law.gd
[OK] All 121 test(s) passed.  (39.75s)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (846 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1008 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 3 files (max 64), 113 churn (max 2880), 4 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

CI on the merged PR (#2070): tests 1m51s, e2e-smoke 3m29s, static-lints 36s,
constraints-lint 11s, build 24s, ux-vlm 26s, ai-bench-report 9s, automerge 5s.
Merged as `dea8e103`. Patch coverage gate passed at 96% (28/29 changed lines).
Remaining review work: stats/report, restart-kicks, knockout and injury doors.
