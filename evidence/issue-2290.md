# Evidence — issue #2290 (container)

- Issue: https://github.com/waigore/footballsim/issues/2290 — AFC Champions League Elite and AFC Champions League Two, East/West zones, fixed 2026/27 access, dynamic multi-cycle qualification and prizes.
- Sub-issues and evidence:

| Sub-issue | Scope | PRs (merged) | Evidence |
|---|---|---|---|
| #2291 | Wiki: AFC rules page, Design Record DR-20261223-02, prize tables and multi-cycle qualification | wiki | [evidence/issue-2291](evidence/issue-2291) |
| #2292 | Data: seed ACLE/ACL2, East/West clubs and stubs, league regions toggle, AFC prize tables | #2413 | [evidence/issue-2292](evidence/issue-2292) |
| #2293 | Sim: formats, zone-separated stages, cross-zone Finals, dynamic regeneration, NZ filter, prizes, live bands, Levain byes, formal verification | #2428, #2429, #2438, #2443, #2444, #2445, #2446, #2457, #2465 | [evidence/issue-2293](evidence/issue-2293) |
| #2294 | UX: wizard toggle, AFC hub and stage tables/brackets, AFC Night cards, live bands, honours and ledger | #2434, #2444, #2447, #2457, #2463, #2465, #2469 (merged) | [evidence/issue-2294](evidence/issue-2294) |

- Platform(s) exercised: desktop 1600×900, phone 390×844/411×914, headless simulation and formal harness; Godot 4.7.

## Expected

Players can enable the AFC club competitions in the New League wizard, follow
ACL Elite and ACL Two from the August preliminaries through the East/West league
and group stages, regional knockouts and cross-zone Finals, with live Asian
qualification bands on A-League Men, J1 League and K League 1, AFC Night
fixture cards, honours and prize money, and all rules on the wiki.

## Proof

### Acceptance

| Container acceptance item | Proof |
|---------------------------|-------|
| Player-visible outcome works on desktop and mobile | [evidence/issue-2294](evidence/issue-2294) — ux-vlm screenshots and phone layout assertions |
| Sub-issues cover the agreed workstreams | #2291 wiki, #2292 data, #2293 sim, #2294 UX — all evidence pages above |
| Wiki updated with the new Asian continental rules page and Design Record | [evidence/issue-2291](evidence/issue-2291), [AFC Continental Competitions](../afc), [DR-20261223-02](../dr-20261223-02), [Design Changelog](../design-changelog) |

### Formal verification

```text
$ python3 tools/constraints/check.py --domain afc-access --check --print-summary
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
```

`C-AFC-01`..`C-AFC-07` in the registry with prose mirror
[afc-access-constraints](../afc-access-constraints): Tier A runtime oracle
(`scripts/sim/league/afc_access_constraints.gd`), Tier B seeded fuzz
(`tests/test_afc_access_constraints.gd`), Tier C Alloy
(`tools/formal/afc_access/model.als` with eight broken plants in the tier-2
`alloy` job), and registry lint.

### Tests on main

```text
$ gd-tools test tests/test_afc_seed.gd
Total: 5  Passed: 5  Failed: 0  Skipped: 0  Duration: 0.39s
[OK] All 5 test(s) passed.

$ gd-tools test tests/test_afc_core.gd tests/test_afc_entries.gd \
    tests/test_afc_finals.gd tests/test_afc_access_constraints.gd \
    tests/test_afc_projection.gd
Total: 44  Passed: 44  Failed: 0  Skipped: 0  Duration: 104.35s
[OK] All 44 test(s) passed.

$ gd-tools test tests/test_afc_ui.gd tests/test_afc_registration.gd
Total: 7  Passed: 7  Failed: 0  Skipped: 0  Duration: 20.83s
[OK] All 7 test(s) passed.
```

## Notes

- The Wiki sub-issue (#2291) published the rules first and corrected the AFC
  prize figures to the 2026/27 regulations (`$10m` ACL Elite champion, `$4m`
  runner-up, wins only); Data and Sim follow those figures.
- Out of scope as agreed: AFC Challenge League, rolling coefficient rankings
  that move association slot counts across seasons, and the Club World Cup.
