# Evidence — issue #2257 (container)

- Issue: https://github.com/waigore/footballsim/issues/2257 — Australia: the A-League Men as a closed league with the Finals Series, the Australia Cup, the Australian cycle, visa and salary-cap rules, and Asian places.
- Sub-issues and evidence:

| Sub-issue | Scope | PRs (merged) | Evidence |
|---|---|---|---|
| #2258 | Wiki rules: A-League Men, Finals Series, Australia Cup, cycle, visa and salary cap | wiki (DR-20261222-03) | [evidence/issue-2258](evidence/issue-2258) |
| #2259 | Data: A-League Men seed, Australia Cup, market rules | #2295, #2298 | [evidence/issue-2259](evidence/issue-2259) |
| #2260 | Sim: closed league, cycle, Finals Series, Australia Cup, visa and salary cap | #2295, #2300, #2304, #2307, #2309, #2311, #2313, #2314, #2328, #2334, #2347, #2351 | [evidence/issue-2260](evidence/issue-2260) |
| #2261 | UX: wizard, finals table, RULES, Finals sheet, Premiers and Champions, cup, registration, windows | #2314, #2330, #2334, #2349, #2350, #2351, #2362, #2369, #2371, #2376, #2386, #2393 | [evidence/issue-2261](evidence/issue-2261) |

- Platform(s) exercised: desktop 1600×900 and phone layout.

## Expected

A player can start an Australia save, watch a closed A-League Men season run across the year boundary, see the top six enter the Finals Series, see Premiers and Champions named separately, follow the Australia Cup to a neutral final, and see visa, roster, salary-cap and marquee rules enforced in the market and shown in the encyclopedia.

## Proof

All four sub-issues carry their own proof pages above.

Wiki follow-up (after first review): [Multi-season](multi-season) now covers the independent Australian cycle and the June `AUSTRALIA SEASON COMPLETE` podium; [Market AI](market-ai) covers the Australian salary-cap, marquee and visa shortlist rules; [Simulation rules](simulation-rules) lists A-League Men and the Australia Cup. The Australia test suites pass on main @ db9ed179 (40/40), and the season geometry constraints include the Asian place checks (C-GEOM-21) from #2351.
