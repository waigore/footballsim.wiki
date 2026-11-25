# Evidence — issue #164

- Issue: [Feature] Match view: Goals only mode (container) —
  https://github.com/waigore/footballsim/issues/164 (sub-issues #165, #166)
- PR: [#184](https://github.com/waigore/footballsim/pull/184) — merged
  (7bc4e3b); goals only, the third match view. Plus
  [#193](https://github.com/waigore/footballsim/pull/193) (merged b22d194) —
  tools only, the portrait capture below.
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900
  (`chrome_scale = 1.250`, design space 1280×720), and the phone design space
  727×409 and 913×411 by scaling the overlay; suites and the smoke run headless.
- Design: [DR-20261125-20](dr-20261125-20).

## Expected

- Modes are **Highlights (default)**, **Goals only** and **Full Match**; `H` and
  the mode door cycle Highlights → Goals only → Full Match → Highlights.
- Goals only rewinds **only on scored goals** — converted penalties and own goals
  included — and fast-sims shots, corners, cards and a penalty that never scored.
- Skip ends the current goal replay; the fast-sim budget is the Highlights one.
- The mode door label and the status copy distinguish Goals only from the other
  two views.
- The last view is remembered in prefs and set from the Settings sheet; the
  launcher's `--clear-cache` returns it to Highlights.
- Stored report goal clips keep being captured while watching, in either replay
  view.
- Desktop and mobile both usable; the Settings control has mouse, touch and a
  keyboard route.

## Proof

### The three views on the match bar

Highlights simming — the chip waits on the next chance, the door reads
`HIGHLIGHTS`, the status line `HIGHLIGHTS · SIMMING 24x`:

![Highlights simming](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-highlights-simming.png)

Goals only simming — the chip waits on the next goal, the door reads
`GOALS ONLY`, the status line `GOALS ONLY · SIMMING 24x`, the speed door reads
`SIM`:

![Goals only simming](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-goals-simming.png)

Goals only live — a goal replay is open: the status line reads
`GOALS ONLY · LIVE` and the `◀ REPLAY` flag is up:

![Goals only live](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-goals-live.png)

Full Match — the door reads `FULL MATCH`, the status line carries the chosen
speed (`FULL MATCH · 2x`) and no chip is drawn:

![Full match](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-full-match.png)

### The Settings row

The sheet on desktop, one shot per segment. `MATCH VIEW` rides the segments'
line on a wide card; the chosen view is gold with a rule under it and the `1` /
`2` / `3` key line is printed under each caption:

![Settings with Highlights chosen](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-settings-highlights.png)

![Settings with Goals only chosen](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-settings-goals.png)

![Settings with Full match chosen](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-settings-full.png)

The phone design space (727×409): the same card with three rows, the compressed
layout (no volume hint, no track end labels, no dividers), and no key numbers —
touch has no keyboard:

![Phone settings with the match view row](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-phone-settings.png)

A portrait design space (500×583 design units): the card is narrower than the
inline threshold, so `MATCH VIEW` stacks above its three segments and the
segments share the card's width, still 44 units tall:

![Portrait settings with the stacked match view row](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-portrait-settings.png)

The phone match bar carries the same door: `GOALS ONLY`, `SIMULATING · NEXT
GOAL`, `GOALS ONLY · SIMMING 24x`.

![Phone match bar in Goals only](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-164-phone-goals-simming.png)

### The capture ran against the real scene

`tools/match_mode_shots.gd` boots `scenes/main.tscn`, kicks off the #157
briefing, poses each view and prints what it shot:

```text
highlights simming: mode=highlights door=HIGHLIGHTS chip=SIMULATING  ·  NEXT CHANCE status=HIGHLIGHTS  ·  SIMMING 24x fast=true
goals only simming: mode=goals door=GOALS ONLY chip=SIMULATING  ·  NEXT GOAL status=GOALS ONLY  ·  SIMMING 24x fast=true
goals only live: mode=goals door=GOALS ONLY chip=SIMULATING  ·  NEXT GOAL status=GOALS ONLY  ·  LIVE fast=false
full match 2x: mode=full door=FULL MATCH chip= status=FULL MATCH  ·  2x fast=false
highlights: settings vp=(1280.0, 720.0) card=[P: (360.0, 216.0), S: (560.0, 366.0)] mode=highlights segs=[[P: (544.0, 518.0), S: (112.0, 44.0)], [P: (664.0, 518.0), S: (112.0, 44.0)], [P: (784.0, 518.0), S: (112.0, 44.0)]]
portrait goals: settings vp=(500.0, 583.125) card=[P: (24.0, 192.4312), S: (452.0, 366.0)] mode=goals segs=[[P: (48.0, 496.4313), S: (129.3333, 44.0)], [P: (185.3333, 496.4313), S: (129.3333, 44.0)], [P: (322.6667, 496.4313), S: (129.3333, 44.0)]]
phone goals: settings vp=(727.2727, 409.0909) card=[P: (83.63635, 135.0), S: (560.0, 262.0909)] mode=goals segs=[[P: (267.6364, 341.0909), S: (112.0, 44.0)], [P: (387.6364, 341.0909), S: (112.0, 44.0)], [P: (507.6364, 341.0909), S: (112.0, 44.0)]]
```

### Tests

`tests/test_match_mode.gd` (16 tests) covers the pref (default, round trip,
unknown/mistyped values, three keys in one file), the door and `H` cycle,
relaunch restore and a cleared cache, the tick budget, Skip inside a goal replay,
the Goals only trigger filter (shot / corner / card / missed penalty do not
rewind, a goal does, Highlights still replays a shot), the status and chip copy,
the Settings read/write/follow, the settings keys, and the segment geometry at
1600×900, 1280×720, 913×411, 800×360 and 415×923 (each segment 44 units tall,
inside the card, clear of the track, the HUD switch, the volume steps and BACK).

`tests/test_goal_highlights.gd` adds the ring side: Goals only rewinds on a goal
and not on a chance, and still cuts the report clip.

CI on PR #184 — tier-1 impacted suites, `tests` job:

```text
[OK] All 446 test(s) passed.
TOTAL │ 215 changed │ 199 covered │ 16 uncovered │ 199/215 (93%)
Patch coverage gate: PASS (93% vs 80% required)
```

## Notes

- Acceptance: a new match opens in Highlights unless prefs say otherwise; Goals
  only replays scored goals only; the door and `H` cycle three views; Settings
  reads and writes the same choice; the choice survives a relaunch and
  `--clear-cache` resets it; the capture keeps cutting report clips.
- Wiki follow-ups done with the code: [UX — Match screen](ux/match-screen) (the
  control-bar door, a new **Match views** section, the states table, the HUD
  show/hide copy), [UX — Settings](ux/settings) (third row, keys, compressed
  layout), [UX](ux) (settings description),
  [DR-20261125-20](dr-20261125-20) and the Design Changelog.
- Sub-issues #165 (viewer mode, director filter, HUD, prefs) and #166 (Settings
  control) are covered by this one PR; their labels are updated with the
  container's.
