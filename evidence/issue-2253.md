# Evidence — issue #2253

- Issue: https://github.com/waigore/footballsim/issues/2253
- PRs: https://github.com/waigore/footballsim/pull/2263 (merged), https://github.com/waigore/footballsim/pull/2318 (merged, review follow-up)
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

### Review follow-up (PR #2318, merged as `955feeb1`)
Tier C Alloy on merged `main` (Alloy 6.2.0 jar, OpenJDK 17, Linux):
```text
$ python3 tools/formal/alloy_check.py --model tools/formal/conmebol_access/model.als --broken-from data/conmebol_access_plants.json
alloy: model.als clean and satisfiable; 7 broken variant(s) caught
exit=0
$ python3 tools/constraints/check.py --domain conmebol_access --check --plants --alloy tools/formal/conmebol_access/model.als
9 predicates, 9 with tiers, 0 deferred, 9 plants, 1 controls, 7 alloy maps
exit=0
```

Title-holder ordering, from `tests/test_conmebol_foundations.gd` and `tests/test_sa_conmebol.gd` (all 29 passed locally; PR CI tests, constraints-lint, static-lints, e2e-smoke and build all green):
- A holder who also topped its league keeps its bonus berth. The Libertadores group stage has 28 direct entrants: Brazil and Argentina get 5 domestic places plus the holder each, F2 has 13 entrants and F1 has 6, and no club enters twice.
- One association holding both titles gets two berths. Brazil has 7 group-stage clubs and the field stays at 28, even when the same club is named for both titles.
- A stub-nation holder (Bolivia) takes a group-stage berth and its reserve stub backfills Sudamericana F1. Last season's drifted roles (an F1 club re-roled to the group stage) rebuild to the frozen order.
- The `C-CONM-01` oracle allows one extra berth per Recopa champion, and the seeded field reads green.

## Notes
- Wiki pages updated: `dr-20261222-02.md`, `design-records.md`, `design-changelog.md`, `conmebol-access-constraints.md`, `conmebol.md`, `transfers.md`, `finances.md`, `youth-intake.md`, `Evidence.md`.
- Review follow-up: holders are seated before domestic places, inactive associations rebuild from the frozen ranking, `model.als` scopes `PrizePayout` on every command, and `broken/duplicate_prize_payout.als` is standalone. A new `broken/holder_displaces_domestic.als` variant is caught. DR-20261222-02 has a dated revision section.
- Formal verification: `C-CONM-01`, `C-CONM-08`, and `C-CONM-09` verified across registry, prose mirror, runtime oracle, ownership map, and Alloy model.
