# Evidence — issue #1146

- Issue: https://github.com/waigore/footballsim/issues/1146
- PRs: https://github.com/waigore/footballsim/pull/1167 (movement domain) · https://github.com/waigore/footballsim/pull/1169 (OOP block) · https://github.com/waigore/footballsim/pull/1172 (IP runs) · https://github.com/waigore/footballsim/pull/1174 (hills gate) — all merged
- Platform(s) exercised: Linux headless sim (Godot 4.7.2); pure sim + docs, shared by desktop and mobile.

## Expected

One unified real-world-aligned movement model for both sides of the ball, with a
plain-English definition and deterministic computation sketch for every metric,
formation-line clustering across all twelve formations, the AI-param vs
frozen-eval-band split, and the wiki + Design Record updated.

## Proof

### Wiki published
- [Match movement constraints](https://github.com/waigore/footballsim/wiki/match-movement-constraints) — the OOP + IP predicate catalogue (`C-MOVE-01..10`), tier table, and the frozen band-pass rule.
- [Match AI](https://github.com/waigore/footballsim/wiki/match-ai) — defending shape (block anchoring, pendulum, tuck, presser stickiness, wing-backs) and the new Attacking movement section (typed runs, lifecycle, on-ball link, lever coupling).
- [Live tactics](https://github.com/waigore/footballsim/wiki/tactics) — the lever→movement mapping row.
- [Match shape constraints](https://github.com/waigore/footballsim/wiki/match-shape-constraints) and [Poisson outcome model](https://github.com/waigore/footballsim/wiki/poisson-model) — cross-links to the movement domain and the landing gate.
- [DR-20261205-01](https://github.com/waigore/footballsim/wiki/dr-20261205-01) + Design Records index + Design Changelog entries (base record plus #1147, #1152 and #1149 amendments).

### Machine mirror
`data/match_movement_constraints.json` / `.md` lock the ten predicate IDs; the
checker `python tools/check_match_movement_constraints.py --check --print-summary`
passes (10 predicates, 4 tiered, 6 deferred).

## Notes

The shared geometry (five corridors, tactical phases, formation-line clustering)
is realised in `MatchMovementConstraints.line_groups` and
`MatchAIDefence.formation_lines`, which cluster the same way home and away across
all twelve `TeamData.FORMATIONS`.
