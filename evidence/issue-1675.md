# Evidence — issue #1675

- Issue: https://github.com/waigore/footballsim/issues/1675 (part of #1533, container #1529)
- PRs: fold batch https://github.com/waigore/footballsim/pull/1877 (merged)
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

Remaining: the narrow doors, the drive-once probe and the availability doors.
