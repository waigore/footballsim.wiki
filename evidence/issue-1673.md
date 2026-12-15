# Evidence — issue #1673

- Issue: https://github.com/waigore/footballsim/issues/1673 (part of #1533, container #1529)
- PRs: https://github.com/waigore/footballsim/pull/1792 (merged as `93ee6588`)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2, Python 3.11

## Expected

- The three interest suites no longer name `LeagueSave.current` / `LeagueSave.new()`.
- `LeagueSaveBoot` cone at most 15 with headroom (target 14); the stray knob lands
  without growing any public-method ratchet.
- `scripts/data/league_save.gd` has at most 15 direct suites and its pin is
  deleted from `tools/arch/arch_test_hubs.toml`.
- Caps and the tier-1 wall hold.

## Proof

### What changed

| File | Change |
|------|--------|
| `scripts/data/league_save_boot.gd` | new `attach(save)` door for the live-save pointer; `attach(null)` detaches |
| `tests/support/scratch.gd` | `stray_save` static **property** (getter returns a fresh unopened save) |
| `tests/test_interest_capture.gd` | `LeagueSave.current = …` → `LeagueSaveBoot.attach(…)` (4 uses) |
| `tests/test_league_interest_news.gd` | same door (2 uses) |
| `tests/test_interest_store.gd` | `LeagueSave.new()` → `TestScratch.stray_save` |
| `tests/test_multi_league.gd` | `LeagueSave.new()` → `TestScratch.stray_save` |
| `tools/arch/arch_test_hubs.toml` | `scripts/data/league_save.gd` pin deleted |

The stray save is a property, not a method, because the scratch hub has a
non-growing public-method ratchet (same precedent as the #1642 `save_dir` knob).

### Measured direct-suite drop

```text
scripts/data/league_save.gd    18 -> 15   (pin deleted)
scripts/data/league_save_boot.gd   12 -> 14   (headroom kept, cap 15)
```

Current fan-out after the slice:

```text
 120  scripts/data/pl_db.gd                  (foundation)
 118  tests/support/scratch.gd
 105  scripts/sim/league/league_season.gd
  74  tests/support/season_mint.gd
  44  scripts/data/teams.gd
  38  scripts/sim/match_engine/match_engine.gd
  25  scripts/ui/ui_theme.gd                 (foundation)
  19  scripts/ui/league_screen.gd            (pin at 15)
  15  scripts/data/league_save.gd            (no pin: at the threshold)
-- 8 measured hubs over 15 direct suites
```

### Logs

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (772 .gd files, 8 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 928 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 7 files (max 64), 41 churn (max 2880), 30 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ gd-tools test --timeout 240 --parallel 4 <impacted suites>
760 passed, 0 failed  (1009.96 s)

# CI: tests 8m16s (hit the 8-min wall on a slow runner) -> rerun -> pass 7m0s
# e2e-smoke pass 2m30s; static-lints, constraints-lint, build, ux-vlm, ai-bench-report pass
```

## Notes

- No production behaviour change: `attach` only sets the pointer that
  `LeagueSaveBoot.open` / `close` already own.
- Caps hold: `LeagueSaveBoot` 14/15, `scratch` hub method count unchanged.
- #1533 stays open: the `< 5` foundation-hub ceiling is not met yet (8 pins).
