# Evidence — issue #11

- Issue: https://github.com/waigore/footballsim/issues/11
- PRs: https://github.com/waigore/footballsim/pull/18 · https://github.com/waigore/footballsim/pull/19 (merged)
- Platform(s) exercised: desktop 1600×900 and compact landscape 1280×720 (same shared sim + HUD canvas used on phone/tablet); Android/iOS packaging not rebuilt in this pass.
- Design record: [DR-20261122-05](../dr-20261122-05)

## Expected

Both sides' real managers make visible tactics and substitution decisions during a match; tactics changes stay rare (about 2–3 per side); substitutions obey IFAB limits and windows; commentary, event log and an overlay show the changes on desktop and mobile; the same seed produces the same managerial decisions; sub-issues #12–#17 cover the workstreams and the wiki is updated.

## Proof

### Screenshots

Substitution card (desktop 1600×900):

![Manager substitution card](images/issue-11-manager-sub.png)

Tactics card (desktop 1600×900):

![Manager tactics card](images/issue-11-manager-tactics.png)

Compact landscape 1280×720 — the card stays clear of the fixture panel, stats and control bar:

![Manager card at compact viewport](images/issue-11-manager-compact.png)

### Logs

- Whole-match probe (three seeded matches, decision log, subs and windows): [`logs/issue-11-probe-managers.log`](logs/issue-11-probe-managers.log)
- Test suite (85 tests, 0 failures): [`logs/issue-11-tests.log`](logs/issue-11-tests.log)
- Lints + impact map: [`logs/issue-11-lints.log`](logs/issue-11-lints.log)
- Score environment census, branch: [`logs/issue-11-census-branch.log`](logs/issue-11-census-branch.log) · main baseline: [`logs/issue-11-census-main.log`](logs/issue-11-census-main.log)

Probe highlights (seeds 1001–1003): tactics changes per side 1–3 (3 matches: 1/2, 2/3, 2/3 — mean 2.17); substitutions 1–4 per side; windows never exceeded 3; snapshot round-trip of the tactics board true in every match.

Census (4 matches MUN v MCI): branch goals 0.75–3.25 against λ 1.14–2.10, xG 0.77–2.65; baseline main 0.75–2.25 against the same λ, xG 1.37–2.91. Overall scoring environment is unchanged within the model's noise; goals track xG.

### Checks

CI on PR #18 and #19: `tests`, `arch-lint`, `docs-lint`, `skills-isolation`, `build`, `e2e-smoke`, `ai-bench-report` — all pass. Patch coverage gate 86% vs 80% required.

## Notes

| Acceptance item | Where proven |
|---|---|
| Real managers make visible tactics/sub decisions | probe log; screenshots; `test_managers`, `test_manager_subs` |
| Tactics feel rare (~2–3/side) | probe logs (mean 2.17); calibration test over 60 simulated matches |
| Subs obey IFAB limits/windows | `test_manager_subs` (5 changes, 3 windows, shared window, half-time free, injury, no-window short side); probe windows 3/3 |
| Commentary + event log + overlay, desktop and mobile | screenshots at both viewports; `test_hud_chrome` card cases; event types `tactics`/`substitution` |
| Same seed → same decisions | `test_same_seed_same_managerial_decisions`; probe snapshot round-trip |
| Sub-issues cover workstreams | #12 identity, #13 tactics, #14 engine, #15 subs, #16 UX, #17 wiki — evidence pages linked from [Evidence](../Evidence) |
| Wiki updated | [Live tactics](../tactics), [Match](../match), [Substitutions](../substitutions), [Match AI](../match-ai), [UX — Match screen](../ux/match-screen), indexes, [DR-20261122-05](../dr-20261122-05) |

Child pages: [issue-12](issue-12) · [issue-13](issue-13) · [issue-14](issue-14) · [issue-15](issue-15) · [issue-16](issue-16) · [issue-17](issue-17).
