# Evidence — issue #2293

- Issue: https://github.com/waigore/footballsim/issues/2293 (container https://github.com/waigore/footballsim/issues/2290)
- PRs (squash, all merged):
  - https://github.com/waigore/footballsim/pull/2428 — play ACL Elite and ACL Two through East/West stages and Finals
  - https://github.com/waigore/footballsim/pull/2429 — boot ACL Elite and ACL Two from an Asian save and join the August–May cycle
  - https://github.com/waigore/footballsim/pull/2438 — prove ACL Elite and ACL Two access with the `afc-access` constraint domain
  - https://github.com/waigore/footballsim/pull/2443 — plan the next ACLE/ACL2 field at the 1 August draw and roll AFC across seasons
  - https://github.com/waigore/footballsim/pull/2444 — project live AFC places and seed Levain byes from AFC entrants
  - https://github.com/waigore/footballsim/pull/2445 — fuzz `LeagueAfcEntries` plans against `afc-access` and audit the regenerated field
  - https://github.com/waigore/footballsim/pull/2446 — AFC ban pool, registration lists and entrant declarations
  - https://github.com/waigore/footballsim/pull/2457 — persist live table bands with the league rules
  - https://github.com/waigore/footballsim/pull/2465 — keep league rules and active bands when syncing
- Platform(s) exercised: headless Godot simulation tests; desktop and mobile share the sim modules; formal harness on Linux

## Expected

ACL Elite and ACL Two run full autumn-to-spring seasons with:
16 West + 16 East clubs, zone-separated tables and knockouts, cross-zone Finals,
multi-cycle regeneration from finished domestic tables and cup winners, no New
Zealand clubs through Australia (with pass-down), title-holder handling,
authored inactive stubs preserved, idempotent Asian prize settlement, no
foreign-player matchday cap, live qualification projection on A-League Men, J1
League and K League 1, and Levain Cup byes for Japanese Asian entrants.

## Proof

| Acceptance item | Landed in | Proof |
|-----------------|-----------|-------|
| Both competitions run preliminaries to a single champion | #2428, #2429 | `tests/test_afc_core.gd`, `tests/test_afc_finals.gd` (`test_each_competition_crowns_one_champion`) |
| Zones stay apart through ACL Elite R16 and ACL Two semi-finals, then cross in the Finals | #2428 | `tests/test_afc_finals.gd` (`test_round_of_16_stays_inside_each_zone`, `test_elite_quarter_finals_are_east_against_west`, `test_two_final_is_west_against_east`); `C-AFC-03`, `C-AFC-04` |
| Dynamic regeneration fills active slots across cycles without duplicates; inactive stubs preserved | #2443, #2445 | `tests/test_afc_entries.gd`, `tests/test_afc_access_constraints.gd` (Tier B fuzz) |
| Zero New Zealand clubs ever enter; slots pass down cleanly | #2443, #2445 | `tests/test_afc_entries.gd` (`test_australia_skips_new_zealand_and_keeps_stub_winners`); `C-AFC-05` |
| Asian prizes settle once per round; no foreign-player cap blocks Asian lineups | #2428, #2446, #2465 | `tests/test_afc_finals.gd` (`test_prizes_settle_once`), `tests/test_afc_access_constraints.gd` (`test_prizes_settle_idempotently`), `tests/test_afc_registration.gd` (`no_foreign_cap`, list 25, no quotas) |
| Levain Cup gives Japanese AFC entrants early-round byes | #2444 | `tests/test_afc_projection.gd` (`test_levain_byes_go_to_the_japanese_afc_entrants`), `tests/test_japan_cups.gd` |
| Live qualification projection replaces display-only bands and survives reload | #2444, #2457, #2465 | `tests/test_afc_projection.gd` (`test_live_japan_bands_follow_the_afc_access`, `test_korea_and_australia_project_live_places`, `test_live_bands_survive_a_reload`, `test_older_save_reload_keeps_all_three_leagues_live`) |
| No size-allowlist or direct-consumer-cap violations; desktop and mobile | #2428–#2465 | CI tier 1 (arch-lint, tests-plan, tests shards, ux-vlm) green on each merged PR |

### Sim suite on main

```text
$ gd-tools test tests/test_afc_core.gd tests/test_afc_entries.gd \
    tests/test_afc_finals.gd tests/test_afc_access_constraints.gd \
    tests/test_afc_projection.gd
Total: 44  Passed: 44  Failed: 0  Skipped: 0  Duration: 104.35s
[OK] All 44 test(s) passed.

$ gd-tools test tests/test_afc_ui.gd tests/test_afc_registration.gd
Total: 7  Passed: 7  Failed: 0  Skipped: 0  Duration: 20.83s
[OK] All 7 test(s) passed.
```

### Formal verification — `afc-access`

Registry and prose mirror:
- `data/afc_access_constraints.json`, `data/afc_access_constraints.md`,
  [afc-access-constraints](../afc-access-constraints)
- Predicates `C-AFC-01`..`C-AFC-07` (entrant counts, zone separation, cross-zone
  Finals, no New Zealand clubs, regeneration without duplicates, prize
  idempotence)
- Tiers A, B and C wired: runtime oracle `scripts/sim/league/afc_access_constraints.gd`,
  seeded fuzz `tests/test_afc_access_constraints.gd`, Alloy
  `tools/formal/afc_access/model.als` plus eight broken plants, and the tier-2
  `alloy` job (`afc_access` in `.github/workflows/tier2.yml`)

```text
$ python3 tools/constraints/check.py --domain afc-access --check --print-summary
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
```

```text
$ python3 tools/constraints/check.py --domain afc-access --alloy \
    tools/formal/afc_access/model.als
```

Alloy and the eight broken plants run in the tier-2 `alloy` job; the CI
`constraints-lint` check verifies the registry and its prose mirror on every PR.

## Notes

- The `afc-access` domain follows the `conmebol-access` pattern
  ([conmebol-access-constraints](../conmebol-access-constraints)).
- The Design Record [DR-20261223-02](../dr-20261223-02) and the
  [AFC Continental Competitions](../afc) page are the rules source of truth.
