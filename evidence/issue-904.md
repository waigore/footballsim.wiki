# Evidence — issue #904

- Issue: https://github.com/waigore/footballsim/issues/904
- PRs: https://github.com/waigore/footballsim/pull/1245 (merged);
  https://github.com/waigore/footballsim/pull/1251 (corner-box pin)
- Platform(s) exercised: macOS desktop and the compact (phone) HUD pose of the
  same shared match engine

## Expected

The nearest outfielder takes a corner or free kick; a near-post routine aims at
the post nearer that flag; opponents stay outside 9.15 m for the whole wait,
with the goal-line exception only on free kicks; and a free kick after a foul
waits the same 2.8 s as any other free kick. Corners and free kicks hold the
ring on every restart tick, the hold scales with a late lead and time-wasting,
and the design reaches the wiki.

## Proof

### Screenshots

Corner, desktop:

![Corner, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-904-corner.png)

Corner, phone pose:

![Corner, phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-904-corner-phone.png)

Free kick, desktop:

![Free kick, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-904-free-kick.png)

Free kick, phone pose:

![Free kick, phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-904-free-kick-phone.png)

The bottom-left commentary names the restart in both poses (“20' CORNER —
Corner kick, MUN”, “20' FREE KICK — Free kick to MUN”).

### The corner box

`_arrange_corner` sends up to four box roles (ST, RCB, LCB, CAM, RW, LW, RDM,
LDM) to four spots in the six-yard box — 4.2 m and 2.6 m off the goal line,
5.4 m and 1.7 m off centre — nearest the goal mouth first, as targets (they
run), with the keeper and the non-box roles left alone and the mirror to the
other goal. Pinned by
`test_a_corner_sends_the_four_nearest_box_roles_to_the_six_yard_box` and
`test_the_corner_box_mirrors_to_the_left_goal` in `tests/test_match_laws.gd`:

```text
gd-tools test tests/test_match_laws.gd
77 passed, 0 failed
```

Mutation check that the pin bites: widening the first spot from 4.2 m to 4.0 m
gives `2 failed, 75 passed`; reverted.

### Logs

`tools/restart_shots.gd` on the live engine, desktop run:

```text
CORNER taker=B. Šeško id=10 wait=3.2 base=3.2
CORNER nearest_opponent=34.14 m
CORNER routine=far_post aim_y=39.50
SHOT restart_904_corner
FREEKICK taker=B. Šeško id=10 wait=2.8 base=2.8
FREEKICK nearest_opponent=10.50 m goal_line_stands=0
SHOT restart_904_free_kick
```

Phone pose (`--ui-scale=2.2`):

```text
CORNER taker=B. Mbeumo id=9 wait=3.2 base=3.2
CORNER nearest_opponent=34.01 m
CORNER routine=far_post aim_y=39.50
FREEKICK taker=B. Šeško id=10 wait=2.8 base=2.8
FREEKICK nearest_opponent=9.55 m goal_line_stands=0
```

The award walk-out puts the closest opponent at 9.55 m, the corner waits 3.2 s
and the foul-path free kick waits its own 2.8 s.

Formal verification (all green in the PR):

```text
check_match_phase_constraints --check --plants --alloy --oracle
26 predicates, 26 with tiers, 0 deferred, 33 plants, 1 controls, 25 alloy maps

check_alloy --model tools/formal/match_phase/model.als
alloy: model.als clean and satisfiable; 25 broken variant(s) caught
```

## Notes

Wiki tasks are done: Restarts, Live tactics, Match AI and Match phase
constraints match the accepted design, and
[DR-20261206-02](https://github.com/waigore/footballsim/wiki/dr-20261206-02)
records it with index and changelog entries. Tier-A oracle, tier-B fuzz plants
and tier-C Alloy facts (four new broken variants) cover the taker, ring, kick,
wait and hold; `C-PHASE-26` carries the token that a lead lengthens and a
deficit shortens.
