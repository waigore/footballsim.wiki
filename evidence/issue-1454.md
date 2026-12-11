# Evidence — issue #1454

- Issue: https://github.com/waigore/footballsim/issues/1454
- Parent: #1453 Data doors and query ceilings
- PRs: #1468 (merged, `c6a946ff`) — arch-lint UI SQLite door ban
- Design Record: [DR-20261209-03](dr-20261209-03)
- Platform(s) exercised: Linux desktop (headless lint); no player-facing change

## Expected

Presentation code under `scripts/ui/`, `scripts/view/` and `ui/` reads only
through data doors. It must not name `PLDatabase`, load `pl_db.gd`, name
`SQLite`, or call `.open_db(` / `.query_with_bindings(`; comments are ignored
and `state.query` is not a false positive. The allowlist holds only the two
profile harness scripts, is shrink-only, and caps at 2 entries. Both the
`--self-test` and the full check run on every PR in `static-lints`.

## Proof

### Allowlist

```text
$ cat tools/arch/arch_ui_sqlite_allowlist.txt
# RUB-P3-03 UI SQLite allowlist — shrink-only, hard cap 2.
# Only the two profile harness scripts may touch PLDatabase/SQLite directly.
scripts/view/profile_scenario.gd
scripts/view/profile_scenario_runs.gd
```

### Direct hits outside the allowlist

```text
$ grep -rnE '\bPLDatabase\b|res://scripts/data/pl_db\.gd|\bSQLite\b|\.open_db\s*\(|\.query_with_bindings\s*\(' \
    scripts/ui scripts/view ui | grep -vE '^scripts/view/profile_scenario(_runs)?\.gd:'
none
```

### Logs

```text
$ python tools/lint/lint_arch.py --self-test
arch-lint self-test OK (UI SQLite door ban).
arch-lint self-test OK (layer graph bans).
arch-lint self-test OK (canonical-owner fingerprints).
arch-lint self-test OK (door branch budget).
arch-lint self-test OK (function-size ratchet).

$ python tools/lint/lint_arch.py --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

CI: `.github/workflows/ci.yml` `static-lints` runs
`python tools/lint/lint_arch.py --self-test` (step "Prove the UI SQLite door
ban catches its samples") and the full `lint_arch.py --require-rules-tests`.

## Notes

`check_ui_data_doors` scans all three roots and ignores comment matches. The
`--self-test` proves a bad sample fails in each root, that `state.query` passes,
and that a profile-allowlisted sample passes. The allowlist policy fails on any
entry above the cap or any entry added vs the base ref (shrink-only).
