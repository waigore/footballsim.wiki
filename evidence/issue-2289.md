# Evidence — issue #2289

- Issue: https://github.com/waigore/footballsim/issues/2289 (container https://github.com/waigore/footballsim/issues/2285)
- PRs (squash; split three ways to keep tier-1 under the shard budget):
  - https://github.com/waigore/footballsim/pull/2382 — Final A / Final B split divider, KOR / KOR2 / KORC picker codes, K League rules callouts, `korea_shots` scenario
  - https://github.com/waigore/footballsim/pull/2384 — matchday foreign cap on pre-match and the encyclopedia (incl. promotion-relegation cap 4)
  - https://github.com/waigore/footballsim/pull/2385 — K1 podium Asian places, K2 play-off ladder and promotion-relegation ties
- Sim: #2288 (split, GF-first standings, play-offs, Korea Cup, calendar cycle)
- Platform(s) exercised: Godot 4.7 under xvfb 1600×900 (`tools/shots/run.gd --theme=korea_shots`, seed 2285), gd-tools suites, CI tier 1 + ux-vlm

## Expected

South Korea reads cleanly across the wizard, split table, play-offs, Korea Cup,
matchday caps and the transfer hub, using the sim from #2288 without new rules.

## Proof

| Acceptance item | Landed in | Proof |
|-----------------|-----------|-------|
| Wizard offers South Korea (K1/K2 floor, cups) | existing generic wizard | `wizard` |
| Hub labels the calendar-year season "2026" | existing (#2288 cycle) | `hub` |
| K1 table: ACLE 1st–2nd, ACLE PS 3rd, barrage, relegation; display only | #2378 Asian bands + #2382 | `table_kl1`, `phone_table_kl1`, `tests/test_korea_ux.gd` |
| Split divider "FINAL A / FINAL B" (split after MD 33, then locked) | #2382 `league_table_view` | `table_kl1_split`, `phone_table_kl1_split` |
| K2 table: champion up, 2nd–5th play-off path | existing bands | `table_kl2` |
| Rules: GF before GD, head-to-head once pairs have met, calendar year, split, barrage, ladder and cross-tier format | #2382 `CompetitionProjectionKorea.rule_notes` | `rules_kl1_notes`, `rules_kl2_notes` |
| Picker tabs read KOR / KOR2 / KORC | #2382 `NARROW_LABELS` | `table_kl1` |
| K2 podium: ladder ties (level → higher seed) and promotion-relegation ties (2 legs, no away goals, ET then pens, foreign cap 4) | #2385 `KoreaPodiumLines` | `podium`, `podium_playoff`, `tests/test_korea_podium_ux.gd` |
| K1 podium: Asian places incl. ACL Two (Korea Cup winner or passed down) | #2385 summary `asia` for KL1 | `podium`, `phone_podium` |
| Korea Cup bracket R1 → F | existing cup view | `cups`, `cup`, `bracket`, `phone_cups` |
| Matchday foreign cap 5 (K1) / 4 (K2), foreign GKs count, cup uncapped | #2384 `PreMatchModel.korea_notice`, `WikiRegistration.korea_lines` | `prematch`, `wiki_team`, `tests/test_korea_caps_ux.gd` |
| Transfer windows KOR winter 1 Jan–26 Mar, summer 20 Jun–20 Jul | existing transfer hub | `transfers_03`, `transfers_07` |

## Screens

![wizard](images/issue-2289-wizard.png)
![hub](images/issue-2289-hub.png)
![K1 table](images/issue-2289-table_kl1.png)
![K1 table phone](images/issue-2289-phone_table_kl1.png)
![K1 split table](images/issue-2289-table_kl1_split.png)
![K1 split table phone](images/issue-2289-phone_table_kl1_split.png)
![K1 rules](images/issue-2289-rules_kl1.png)
![K1 rules notes](images/issue-2289-rules_kl1_notes.png)
![K2 table](images/issue-2289-table_kl2.png)
![K2 rules](images/issue-2289-rules_kl2.png)
![K2 rules notes](images/issue-2289-rules_kl2_notes.png)
![cups](images/issue-2289-cups.png)
![Korea Cup](images/issue-2289-cup.png)
![Korea Cup bracket](images/issue-2289-bracket.png)
![cups phone](images/issue-2289-phone_cups.png)
![transfers March](images/issue-2289-transfers_03.png)
![transfers July](images/issue-2289-transfers_07.png)
![encyclopedia team](images/issue-2289-wiki_team.png)
![pre-match](images/issue-2289-prematch.png)
![podium](images/issue-2289-podium.png)
![podium play-off](images/issue-2289-podium_playoff.png)
![podium phone](images/issue-2289-phone_podium.png)

## Known, not in scope

- Encyclopedia team page sticky header overlaps the first table row while scrolled (pre-existing, all leagues).
- K2 podium shows an empty "RELEGATED" heading (K2 has no relegation; pre-existing bottom-tier behaviour).
- Lots-seed wording mismatch noted in the #2288 handoff left untouched (not asked by #2289).
