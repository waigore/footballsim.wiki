# Evidence — issue #919

- Issue: https://github.com/waigore/footballsim/issues/919
- PRs: [match law #1495](https://github.com/waigore/footballsim/pull/1495) and [stored injury row #1497](https://github.com/waigore/footballsim/pull/1497) — both merged
- Design record: [DR-20261210-02](dr-20261210-02)
- Platform(s) exercised: desktop (1600x900) and handset (913x411 at 2x)

## Expected

In-match injury replacement and ordinary bench picks run one law: the unused
named-bench body in the same job group with the highest condition-adjusted
overall comes on at his own carried condition, nobody who already appeared comes
back on, a knock spends a change and a window only when a body comes on, an
injured keeper is covered without a window, and the injury and its real reason
are visible in the commentary and on the dugout card.

## Proof

### Screenshots

The winger goes down with the bench holding no winger, so the highest
condition-adjusted defender comes on; the card and the ticker name both bodies
and carry the injury reason.

![Injury change on desktop](images/issue-919-injury-change-desktop.png)

With the stoppages used up and a change still in hand, the line states the real
reason and the real headcount instead of spending a window:

![No stoppage left on desktop](images/issue-919-injury-no-window-desktop.png)

The same card reads at handset density (913x411 design at 2x):

![Injury change on a handset](images/issue-919-injury-change-phone.png)

### Logs

```text
replaced INJURY reason=replaced headcount=11 text=D. Dalot is down and can't continue — he's coming off.
replaced SUBSTITUTION reason=injury headcount=0 text=Injury change for MUN: N. Mazraoui comes on for D. Dalot, who cannot continue.
no_window INJURY reason=no_window headcount=10 text=L. Yoro can't continue, but there's no substitution stoppage left — down to 10.
PHONE size=(1826, 822) design=(913.0, 411.0) hud_scale=2.00 touch=true
```

```text
python tools/constraints/check.py --domain substitutions --check --print-summary
9 predicates, 9 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
python tools/constraints/check.py --domain substitutions --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 19 plants, 1 controls, 11 alloy maps
python tools/constraints/check.py --domain availability --check --print-summary
14 predicates, 14 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
python tools/formal/alloy_check.py --model tools/formal/substitutions/model.als --broken-from data/substitutions_plants.json
alloy: model.als clean and satisfiable; 11 broken variant(s) caught
python tools/formal/alloy_check.py --model tools/formal/availability/model.als --broken-from data/availability_plants.json
alloy: model.als clean and satisfiable; 12 broken variant(s) caught
```

The suites: `test_injury_replacement` 12 cases, `test_substitutions_constraints`
and `test_availability_constraints` green, `test_conditions_constraints` green
with the new family counts (9 substitutions, 14 availability).

## Notes

- One knock, one event: the injury line is emitted once, and when a body comes
  on the substitution line carries the injury reason and both names.
- An unreplaced knock names the real cause (no change left, no stoppage left, no
  eligible bench body) and the real headcount; no window is spent when the
  replacement never comes on.
- An injured keeper takes the bench keeper for one change and no window, or the
  settled stand-in at the dead ball for no change and no window.
- Fatigue injuries roll only in open play and never on the keeper slot; a foul
  injury hits the fouled player and keeps the foul's own restart.
- The days-out row is drawn once at settle from the fixture seed and player
  identity; a fixture stores at most one injury row per player
  (`C-AVAIL-14`).
- Wiki pages updated: Injuries, Substitutions, Match AI, Substitutions
  constraints, Availability constraints.
- Predicates: `C-SUB-04` extended, new `C-SUB-08`, `C-SUB-09`, `C-AVAIL-14`.
