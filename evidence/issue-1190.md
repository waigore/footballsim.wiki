# Evidence — #1190 Live Match Sub-Stats (container)

Parent container. The three sub-issues each landed on `main`:

| Sub-issue | Deliverable | PR |
|-----------|-------------|----|
| #1191 | Wiki + docs: the watched match reads sub-stats; Poisson keeps faces | #1202 |
| #1192 | Engine: live Player carries subs; Attrs use locked blends | #1200 |
| #1193 | Formal verification: live-attrs domain (C-ATTR-01..04) | #1201 |

## What changed

The watched match now carries every player's 34-field sub-stat sheet
(`PLRepository.team()` → `Player.subs` → snapshots → `sides_dict`) and derives
its face bars from the pinned locked blend in `scripts/sim/attrs/live_attrs.gd`.
Poisson and the Simplified cards keep the stored face bars, so the two paths
diverge exactly where the sheet is finer.

- Close (< 16 m) and long (≥ 16 m) AI shots read different blends.
- A team-centred specialist multiplier (0.88–1.12) prices the shooter inside
  `expected_goals`.
- `shot_sigma_deg` drives the miss spray.
- `YouthIntake` synthesizes a full sheet instead of `{}`.
- `AttrLiveConstraints` proves the wiring at squad build and on the shot behind
  a test-only switch.

## Proof

On merged `main`:

```
python tools/check_constraints_all.py --check   # 25 registries, 259 facts, 0 pending
python tools/run_constraints_lint.py             # 25 domains pass
gd-tools test tests/test_live_attrs.gd tests/test_live_attrs_constraints.gd \
  tests/test_attributes.gd tests/test_finishing.gd tests/test_match_ai_choices.gd \
  tests/test_constraint_registry.gd               # 104 passed
tools/e2e_smoke.gd                               # 0-0, 127.9 s (budget 130 s)
```

CI on the merge commits: static-lints, constraints-lint, tests (1m50s),
build, e2e-smoke, ux-vlm and ai-bench-report all green.

## Platforms

Headless Godot 4.7.2 (desktop CI). No UI surface changed.
