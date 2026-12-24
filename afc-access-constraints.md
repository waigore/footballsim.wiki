# AFC access constraints

Asia's continental field invariants: who enters the AFC Champions League Elite
(ACL Elite) and AFC Champions League Two (ACL Two), in what numbers, how the
East and West zones stay apart until the Finals, and how the prize money
settles. This page is the prose source of truth; the machine view is
`data/afc_access_constraints.json`, and the repo mirrors this page at
`data/afc_access_constraints.md`, so both move in the same change. The checker
`python tools/constraints/check.py --domain afc-access --check --print-summary`
fails when an ID is on one side and not the other, when an ID repeats, when an
entry has neither tiers nor a deferral, or when a tier is not A, B or C.

This domain reads the field and proves it; it does not own the writers. The
seed writes the frozen 2026/27 field, the entry regeneration
([AFC club competitions](afc)) writes each later season's members, the AFC
draws write the fixtures and groups, and the prize ledger pays the money. This
domain proves their result.

## The predicates

Tiers name the proof that owns the predicate:

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle `AfcAccessConstraints.audit()`, check only | after every AFC draw (`LeagueAfcState.draw_stage`) and in tests; debug builds assert |
| B | Seeded property fuzz in `tests/test_afc_access_constraints.gd` | CI tier 1 (impacted suites) and tier 2 |
| C | Alloy model at `tools/formal/afc_access/` | CI tier 2 `alloy (afc_access)`, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-AFC-01 | ACL Elite seats exactly 36 entrants from the frozen 2026/27 access list: 28 direct league-stage places (14 West + 14 East) and 8 preliminary-stage places (4 West + 4 East), so each zone's league stage holds exactly 16 clubs and every club plays its eight league-stage games. | A, B, C |
| C-AFC-02 | ACL Two seats exactly 35 entrants: 25 direct group-stage places (12 West + 13 East), 6 preliminary-stage places (4 West + 2 East) and the 4 ACL Elite preliminary losers (2 per zone) once that stage is complete, so the group stage draws exactly 32 clubs, 16 per zone, in 8 groups of 4. | A, B, C |
| C-AFC-03 | East and West stay apart until the Finals: every ACL Elite preliminary, league-stage and Round of 16 fixture, and every ACL Two preliminary, group-stage, Round of 16, quarter-final and semi-final fixture pairs two clubs of the same zone; groups A–D hold only West clubs and E–H only East clubs. | A, B, C |
| C-AFC-04 | The Finals cross the zones: every ACL Elite quarter-final is East against West, and the ACL Two final is West against East. | A, B, C |
| C-AFC-05 | No New Zealand club ever enters, is drawn into or plays an AFC club competition; each Australian place passes down to the next eligible Australian club, so Australia always fills exactly its one ACL Elite league-stage, one ACL Elite preliminary and one ACL Two group-stage place unless an Australian title holder moves them. | A, B, C |
| C-AFC-06 | Regeneration fills every association's places without duplicates: no club holds two entries across ACL Elite and ACL Two (a `drop:` row from the ACL Elite preliminary stage is the only exception), every entrant is a seeded club of an AFC association, each association enters exactly its access-list total save the title-holder borrow (the holder's association may gain one place, the lowest-ranked lender in its zone may lose one), the ACL Elite holder holds a league-stage seat and the ACL Two holder an ACL Elite seat, and every inactive association re-enters exactly its authored clubs. | A, B, C |
| C-AFC-07 | Asian prize payouts for ACL Elite and ACL Two come from the published `market_rules.json` `afc` tables and settle idempotently: every ledger prize row is positive and pays once per club, per payment, per season, however often a round is settled. | A, B, C |

Tier B drives `LeagueAfcEntries.plan` across seeded ladders, cup winners and
title holders, and Tier A audits the field again after the 1 August
regeneration.

## Named checks

| Tier | Check | Proves |
|------|-------|--------|
| A | `AfcAccessConstraints.audit()` in `LeagueAfcState.draw_stage` | C-AFC-01..07 after every draw |
| A | `test_finished_season_audits_clean`, `test_planted_breach_fails_the_audit` | a full season stays clean; a planted breach fails |
| A | `test_every_plant_is_caught` | every plant trips its ID; the clean control trips none |
| B | `test_seeded_draws_keep_every_zone_law` | 24 save seeds: preliminary, Swiss league stage, groups, R16, QF and final draws keep C-AFC-01..04 |
| B | `test_seeded_entrant_moves_hold_or_break` | 24 seeded legal swaps stay clean; duplicate, New Zealand and unauthored moves trip C-AFC-05 / 06 |
| B | `test_holder_borrow_moves_one_place` | the title-holder borrow passes; an unheld borrow or unseated holder trips C-AFC-06 |
| B | `test_prizes_settle_idempotently` | seeded re-settles pay nothing twice (C-AFC-07) |
| B | `test_seeded_plans_keep_regeneration_laws` | 24 seeded J1 / K League 1 / A-League ladders, cups (New Zealand included) and holders: every `LeagueAfcEntries.plan` keeps C-AFC-01, 02, 05, 06 |
| A | `test_regenerated_season_audits_clean` | close, 1 August regeneration and redraw: the audit stays clean and the holder is seated |
| C | `C_AFC_01`..`C_AFC_07` in `model.als` | clean and satisfiable |
| C | broken `elite_field_short`, `drop_left_out`, `zone_leak`, `same_zone_final`, `nz_takes_place`, `duplicate_entrant`, `inactive_reshuffled`, `double_settle` | each yields a counterexample |

## Checker

```bash
python tools/constraints/check.py --domain afc-access --check --print-summary
python tools/constraints/check.py --domain afc-access --plants --print-summary
python tools/constraints/check.py --domain afc-access --alloy tools/formal/afc_access/model.als
python tools/constraints/check.py --domain afc-access --oracle scripts/sim/league/afc_access_constraints.gd
python tools/formal/alloy_check.py --model tools/formal/afc_access/model.als \
  --broken-from data/afc_access_plants.json
```

Each plant in `data/afc_access_plants.json` injects a violation and names the
ID it must trip, plus one clean control that must stay green.

Decision: [DR-20261223-02](dr-20261223-02).

## For agents

- Registry: `data/afc_access_constraints.json`; mirror: this page.
- Domain id `afc-access`; family token `AFC`; owns `C-AFC-01..07`.
- One live entry per club per confederation is `C-GEOM-02` (owner
  `season-geometry`), cited by C-AFC-06 with the `drop:` exception; no New
  Zealand club in an AFC band is `C-GEOM-21`, cited by C-AFC-05.
- Do not carry IDs in `.gd` comments; the registry is the machine view.
