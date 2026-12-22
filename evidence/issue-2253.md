# Evidence — issue #2253

- Issue: https://github.com/waigore/footballsim/issues/2253
- PR: https://github.com/waigore/footballsim/pull/2263
- Design Record: [DR-20261222-02](dr-20261222-02)
- Platform(s) exercised: Desktop (macOS, headless Godot 4.7.2)

## Expected
Multi-season rollover populates Libertadores and Sudamericana from finished South American tables and cup winners (with title-holder bonus berths and stub retention for inactive associations), pays CONMEBOL prize money into club ledgers exactly once per round/win/champion (`C-CONM-09`), opens Jan–Mar (`01-05`–`03-31`) and Jul–Sep (`07-01`–`09-02`) South American transfer windows, generates authentically named high-potential Argentine and CONMEBOL youth players, backfills all missing Brazil/Argentina seed ages (`db_version` 70), and reads hemisphere cycle metadata from competition rules and `LeagueRegions`.

## Proof
### Logs
```text
python3 tools/constraints/check.py --domain conmebol-access --check --print-summary
9 predicates, 9 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

python3 tools/constraints/check.py --all --check
36 registries, 383 facts, 0 pending

python3 tools/seed/seed.py pl-snapshot verify
seed: 78 competitions, 1994 clubs, 38956 players, starters 21934, db_version: 70
verify: OK

gd-tools test tests/test_conmebol_foundations.gd tests/test_sa_conmebol.gd
[OK] All 25 test(s) passed. (2.08s)
```

## Notes
- Wiki pages updated: `dr-20261222-02.md`, `design-records.md`, `design-changelog.md`, `conmebol-access-constraints.md`, `conmebol.md`, `transfers.md`, `finances.md`, `youth-intake.md`, `Evidence.md`.
- Formal verification: `C-CONM-01`, `C-CONM-08`, and `C-CONM-09` verified across registry, prose mirror, runtime oracle, ownership map, and Alloy model.
