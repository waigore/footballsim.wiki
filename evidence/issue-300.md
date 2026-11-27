# Evidence — issue #300

- Issue: https://github.com/waigore/footballsim/issues/300
- Change: [DR-20261126-22](dr-20261126-22) — the `crossing` lever now sets a
  side's preference for the cross, as `Live tactics` already promised
- PR: [feat(sim): the crossing lever chooses the cross, not only its error (#301)](https://github.com/waigore/footballsim/pull/301) — merged 2026-11-26
- Platform exercised: macOS desktop, headless Godot 4.7.2. No render, no UI.

## Expected

- A side whose manager raises `crossing` reaches for the cross more often, and
  one told to keep the ball plays the shorter ball.
- A side with the league's default style plays exactly the match it played
  before: the accuracy half of the lever is untouched, and the preference half
  is worth the same 0.28 at 0.5.
- The slope is fitted to the shipped clubs' own spread, not to one seed.

## What was wrong

`Live tactics` lists `crossing` as "cross **preference** and cross **accuracy**"
and the consumption map repeats both halves. `pass_ball` read the lever for the
cross's aim error; `MatchAIPlanning._best_pass` added a flat `+0.28` to the cross
candidate whatever the side's lever was. Every shipped club therefore had the
same appetite for the cross, and no manager change could move it.

## Proof

### The fix is a pure read, and the default is bit-identical

```
cross_pull(style) = -0.72 + crossing · 2.0
cross_pull(0.5)   =  0.28   ← the flat constant the score always carried
cross_pull({})    =  0.28   ← a style with no lever reads the default
```

Pinned by `test_the_default_crossing_level_keeps_the_old_pull` and
`test_the_crossing_lever_moves_the_choice_to_cross`.

### The slope was measured, not guessed

The witness is a staged wide-carrier sweep (`tools/cross_choice_sweep.gd`): 375
carrier/mate geometries, each asked which ball it plays at the lever's low and
high end. A full-match cross count cannot resolve this — a match produces about
five crosses.

| Pull across 0–1 | Cells whose chosen ball changed | Crosses at the low end |
|-----------------|-------------------------------|------------------------|
| flat 0.28 | 2 / 375 | 84 |
| span 1.0 | 89 / 375 | 0 |
| **span 2.0 (shipped)** | **91 / 375** | **0** |

At the shipped slope the lever is worth nothing at 0 (a side told never to cross
plays the shorter ball) and about 1.03 at 1. The seed's own 0.48–0.60 spread is
worth ~0.24 of pass score, which is what decides the close calls.

### The lever moves real matches

Six full MUN v MCI matches, seeds 1000–1005, both sides pinned to the lever's
end, counting the cross involvements the engine records:

```
CROSSING 0.0  crosses=11  passes=21168  per100passes=0.05
CROSSING 1.0  crosses=23  passes=21420  per100passes=0.11
```

Twice the crossings at the high end, on the same seeds and the same pass volume.
The direction matches the staged sweep, which is the measurement with the
resolution to see it.

Re-run on `main` after the merge (375 cells, low vs high lever):

```
CELLS 375  cross@low=0  cross@high=91  CHOICE DIFFERS=91
```

`tests/test_match_ai_choices.gd` — 11/11 pass on the merged build.

### Nothing else moved

- The accuracy half (`pass_ball`'s `sigma *= 1.15 - crossing * 0.30`) is
  unchanged.
- No RNG order, threshold or other lever changed. At the default the pull is the
  same 0.28, so `test_match_ai_choices.gd`, `test_tactics.gd` and
  `test_engine_rules.gd` keep their readings.

## Not in this change

- No retune of the Poisson census constants: chance creation is unchanged at the
  default, and this pass does not claim a level change for a side that has
  deliberately raised its `crossing`.
