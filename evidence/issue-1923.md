# Evidence — issue #1923

- Issue: https://github.com/waigore/footballsim/issues/1923
- Sub-issues: https://github.com/waigore/footballsim/issues/1924 · https://github.com/waigore/footballsim/issues/1925 · https://github.com/waigore/footballsim/issues/1926
- PRs: https://github.com/waigore/footballsim/pull/1948 (data, merged) · https://github.com/waigore/footballsim/pull/1996 (formal verification, merged) · https://github.com/waigore/footballsim/pull/2016 (World Pulse core UX, merged) · https://github.com/waigore/footballsim/pull/2020 (Pulse drawer entry, merged) · https://github.com/waigore/footballsim/pull/2021 (Jobs/Manager pressure UX, merged) · https://github.com/waigore/footballsim/pull/2033 (card door layering and baseline URL fix, merged)
- Platform(s) exercised: headless macOS tests; live 1600×900 captures for league-hub, league-drawer, league-pulse, league-jobs, manager page, league-transfers and encyclopedia; layout suites cover desktop 1600×900, compact phone 913×411 and narrow phone 411×913.

## Expected
World Pulse derives read-only Hot Seat, Club and Player living arcs from the current season's stored rows, with four manager hot-seat bands that match `JobExitLaw` exactly; the League drawer opens `PULSE` at #2 into a browse-only World Pulse screen with lens/category filters, saga-style cards, one-tap Watch doors, a 12-per-view cap and named empty states. Jobs hub adds `UNDER PRESSURE` at #2 and Manager pages show the live band chip with `SEAT` and `TABLE` beside `BOARD`. Formal `C-PULSE-01..03` prove band agreement, determinism and read-only truthfulness; Design Records and wiki pages match.

## Proof

### Screenshots
![league hub](images/issue-1923-league-hub.png)
![league drawer](images/issue-1923-league-drawer.png)
![world pulse](images/issue-1923-league-pulse.png)
![jobs hub](images/issue-1923-league-jobs.png)
![manager page](images/issue-1923-manager.png)
![transfers](images/issue-1923-league-transfers.png)
![encyclopedia](images/issue-1923-encyclopedia.png)

The League drawer capture shows `PULSE` directly below `TODAY'S FIXTURES` at position 2 with its authored icon. The World Pulse capture (refreshed from current main) shows the `WORLD` lens and category chips with counts, two-column arc cards with severity stripes, dated beats, and `CLUB` / `WATCH` door strips. The Jobs hub capture shows `UNDER PRESSURE` directly after `VACANCIES` with danger/gold band text and no one-tap SACK. The Manager page capture shows the live `ON THE BRINK` chip beside the club chip and `BOARD`, `SEAT`, and `TABLE` fields beside each other, with `TEMPERAMENT` kept separate.

### Logs
```text
python3 tools/constraints/check.py --domain pulse --check --print-summary
3 predicates, 3 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

python3 tools/constraints/check.py --domain pulse --oracle scripts/sim/league/pulse_constraints.gd
OK

python3 tools/constraints/run_constraints_lint.py
All 34 domains and the cross-domain pass passed.

gd-tools test tests/test_world_pulse.gd tests/test_pulse_constraints.gd
[OK] All 13 test(s) passed.

gd-tools test tests/test_league_pulse_ui.gd tests/test_ui_league_drawer.gd
[OK] All 37 test(s) passed.

gd-tools test tests/test_league_pulse_ui.gd
[OK] All 11 test(s) passed.

gd-tools test tests/test_ui_league_drawer.gd tests/test_jobs_ui.gd
[OK] All 49 test(s) passed.

gd-tools test tests/test_jobs_ui.gd tests/test_jobs.gd
[OK] All 47 test(s) passed.

python3 tools/lint/lint_arch.py
OK (the only local warning is ignored shots/ux_driver.gd in the working tree)

python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

python3 tools/lint/lint_no_comments.py
All in-scope .gd files are comment-free.

python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK
```

## Notes
- Design Record: [DR-20261217-05](dr-20261217-05).
- Wiki updates: Managerial jobs, UX — Jobs hub, UX — League season, UX — Manager dashboard, UX — Visual rubrics, Pulse constraints, Constraints registry, Design Records, Design Changelog.
- Data PR #1948 carries the pure detector, shared band/yellow helpers, per-day cache, batched queries and data tests. Formal PR #1996 carries the `pulse` registry, prose mirror, runtime oracle and seeded fuzz. UX PR #2016 carries the core World Pulse browse screen, saga cards, doors, empty states, icon and UX VLM registration; drawer PR #2020 adds the `PULSE` row at #2; Jobs/Manager PR #2021 carries the eighth Jobs band and Manager band chip/SEAT/TABLE.
- Existing saves work with no schema migration; derivation is read-only from current-season tables.
