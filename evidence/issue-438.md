# Evidence — issue #438 (container)

- Issue: https://github.com/waigore/footballsim/issues/438
- Sub-issues (all closed + resolved): #439–#454, #473
- Platform(s) exercised: macOS arm64, Godot 4.7.2 headless (`market_sim` + `gd-tools` market suites)
- Wiki domains: [Transfers](transfers) · [Finances](finances) · [Multi-season](multi-season) · [Registration](registration) · [Market AI](market-ai) · [Youth intake](youth-intake) · [UX — Transfer hub](ux/transfer-hub)
- Design spine: [DR-20261128-23](dr-20261128-23) … [DR-20261128-31](dr-20261128-31) (L0)

## Expected (theme)

1. Bootstrap: every player under contract; clubs inside revenue; lists legal or provisional.
2. Determinism: identical AI transcript in `every_day` and `fixture_days` from one seed.
3. Money: cash only moves on `signed`; failed clearance / refused registration leave balances unchanged.
4. Eligibility: signed-but-refused players are `ineligible` and cannot be selected.
5. Rollover: season 2 in the same save with season 1 archived, retirement and youth intake.
6. Agency: god force / block / rewrite; force never bypasses window or list/permit checks.
7. Surfaces: Transfer Hub, inspector, club finances, player contract and news on phone and desktop.
8. Partial sim: every subsystem alone via `market_sim <verb>` with allowlisted modules.
9. Rule gates: every level's behaviour suites green and mapped in `tests/impact_map.toml`.
10. Wiki domains and Design Records cover transfers, finances, multi-season and registration.

## Sub-issues and PRs

| Level | Issue | Merged PRs | Evidence |
|-------|-------|------------|----------|
| L0 wiki + DR | #439 | #479 | [issue-439](issue-439) |
| L1 multi-season | #440 | #491, #531 | [issue-440](issue-440) |
| L2 contracts | #441 | #501 | [issue-441](issue-441) |
| L3 finances | #442 | #505, #532, #535 | [issue-442](issue-442) |
| L4 windows | #443 | #495, #553, #568 | [issue-443](issue-443) |
| L5 deal engine | #444 | #519, #523 | [issue-444](issue-444) |
| L6 loans | #445 | #540 | [issue-445](issue-445) |
| L7 clauses | #446 | #540, #551 | [issue-446](issue-446) |
| L8 clearance | #447 | #540, #551 | [issue-447](issue-447) |
| L9 registration | #448 | #543, #563 | [issue-448](issue-448) |
| L10 FFP | #449 | #563 | [issue-449](issue-449) |
| L11–L12 AI | #450 | #547 | [issue-450](issue-450) |
| L13 youth + retirement | #451 | #548 | [issue-451](issue-451) |
| L14 news | #452 | #553 | [issue-452](issue-452) |
| L15–L16 god + UX | #453 | #553 | [issue-453](issue-453) |
| L17 history / XI / ledger | #454 | #581 | [issue-454](issue-454) |
| L18 market_sim | #473 | #585 | [issue-473](issue-473) |

## Proof

### Theme suites on `main` (2026-11-29)

```text
$ gd-tools test tests/test_market_sandbox.gd tests/test_market_deals.gd \
    tests/test_market_contracts.gd tests/test_market_ai.gd \
    tests/test_market_registration.gd tests/test_market_ui.gd --timeout 240
[OK] All 94 test(s) passed.  (27.16s)
```

### Every `market_sim` verb isolates and returns `ok: true`

```text
$ for v in season contracts windows ledger deal loan clauses clearance \
    register ffp ai youth news move; do tools/market_sim.sh $v --json; done
season     ok seasons=2 retired_s0=318
contracts  ok contracts=12257
windows    ok open summer windows for FA/RFEF/DFB/FIGC
ledger     ok kinds amortisation/commercial/gate/prize/wage
deal       ok state=signed registration=registered
loan       ok state=returned
clauses    ok clause_met + sell_on
clearance  ok
register   ok
ffp        ok
ai         ok signed=68 fingerprint=2551179493 mode=fixture_days
youth      ok seasons=3 intake≈130/club-season
news       ok feed with signed/rumour/forced/blocked/failed
move       ok
```

### Money and eligibility injects

Failed clearance stays `agreed` and does not report a cash move:

```text
$ tools/market_sim.sh deal --inject clearance --json
{"injected":"clearance","ok":false,"state":"agreed","fee":5000000,...}
```

List refusal still signs but marks the player ineligible:

```text
$ tools/market_sim.sh deal --inject registration --json
{"injected":"registration","ok":true,"state":"signed",
 "reason":"list_refused","registration":"ineligible","cash":105134606,...}
```

### Surfaces and agency

Screenshots and god force/block/rewrite gates live on
[evidence/issue-453](issue-453). Determinism and tick budget live on
[evidence/issue-450](issue-450). Rollover, archive and youth live on
[evidence/issue-440](issue-440) and [evidence/issue-451](issue-451).

## Notes

All seventeen sub-issues were closed by review-issue after their own evidence
and merged PRs. This page is the theme roll-up: no further code PR; `main`
already carries every level.
