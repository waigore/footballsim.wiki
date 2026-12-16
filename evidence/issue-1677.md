# Evidence — issue #1677

- Issue: https://github.com/waigore/footballsim/issues/1677 (part of #1533, container #1529)
- PRs: https://github.com/waigore/footballsim/pull/1876 (merged)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2, Python 3.11

## Expected

- Decision recorded with measured numbers.
- Endgame allowlist is `pl_db` + `ui_theme` + at most two support hubs (4 entries).
- Any surface-shrink PR preserves seeds, save dirs and pristine snapshots.

## Proof

### Decision (recorded 2026-12-14)

Both fixtures stay as the two accepted support hubs:

| Fixture | Direct suites | Why it cannot retire |
|---------|---------------|---------------------|
| `tests/support/scratch.gd` | 118 | temp dir + save-dir isolation needed by 90 of 118 suites; no narrower fixture may take the mass (>15 would be a new hub) |
| `tests/support/season_mint.gd` | 75 | 69 of 75 do the snapshot/restore cycle |

Endgame allowlist: `pl_db`, `ui_theme`, `scratch`, `season_mint` = **4 < 5**.

### Surface shrink merged (#1876)

- `test_ui_state.gd` dropped from the scratch hub pin: the suite no longer reaches `TestScratch`.
- Only impacted suite `test_impact_map`: 9/9 passed. `lint_arch.py` OK; `--check-complete` OK with 8 hubs.
- CI on the merged PR: tests 16s, e2e-smoke 8s, all checks green.

A companion change moved the pristine-cache trio (`cache_dir` / `cached` / `keep`)
to `TestPristineSeasons`, but it was withdrawn: its impacted set includes the
pre-existing 264 s `test_market_sandbox` timeout, which pushes the tier-1 job
past the 8-minute wall. It needs its own smaller sizing.

## Notes

- Seeds, PID-namespaced save dirs, the `_live.txt` marker, the 3600 s sweep,
  named snapshots and the pristine cache are untouched by #1876.
