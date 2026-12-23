# Evidence — issue #2284

- Issue: https://github.com/waigore/footballsim/issues/2284 (container https://github.com/waigore/footballsim/issues/2279)
- PRs (squash; split three ways to keep tier-1 under the shard budget):
  - https://github.com/waigore/footballsim/pull/2377 — J1 podium Asian places, J2 play-off ties, winter-break / no-ET rules notes, Levain Cup byes, `japan_shots` scenario
  - https://github.com/waigore/footballsim/pull/2378 — J1 Asian table bands (ACLE / ACLE PS) and JPN picker codes
  - https://github.com/waigore/footballsim/pull/2379 — encyclopedia foreign cap + Partner Nations badge, pre-match foreign-cap notice
- Data: verified against #2363 (64-club Emperor's Cup all in round one, single-leg Levain QF/SF)
- Platform(s) exercised: Godot 4.7 under xvfb 1600×900 (`tools/shots/run.gd --theme=japan_shots`, seed 2279), gd-tools suites, CI tier 1 + ux-vlm

## Expected

Japan reads cleanly across the wizard, tables, play-offs, domestic cups,
matchday caps and the transfer hub, using the sim from #2283 without new rules.

## Proof

| Acceptance item | Landed in | Proof |
|-----------------|-----------|-------|
| Wizard offers Japan (J1/J2 floor) | existing generic wizard | `wizard` |
| J1 table: ACLE 1st–3rd, ACLE PS 4th, relegation; display only | #2378 `LeagueTableChrome.asia_places` | `table_j1`, `phone_table_j1`, `tests/test_japan_table_ux.gd` |
| J2 table: 2 up, 3rd–6th play-off, drop | existing bands | `table_j2` |
| Rules: winter break, head-to-head, J2 play-off no ET / penalties | #2377 `CompetitionProjectionDomestic.notes` | `rules_j1_notes`, `rules_j2_notes`, `tests/test_japan_ux.gd` |
| J2 play-off ties with seeds; level → higher seed | #2377 `LeaguePodiumModel.playoff_lines` | `podium`, `podium_playoff`, `tests/test_ui_podium_body.gd` |
| Podium Asian places incl. ACL2 for the Emperor's Cup winner | #2377 summary `asia` for J1L | `podium`, `phone_podium` |
| Emperor's Cup (all round one) and Levain Cup with four byes | #2377 `LeagueCupView.byes_line` | `cups`, `cup_empc`, `cup_levc`, `bracket_*`, `phone_cups` |
| Matchday foreign cap; Partner Nations exempt; cups uncapped | #2379 `WikiRegistration.japan_lines` / `nation_flags`, `PreMatchModel.cap_notice` | `wiki_team`, `wiki_squad_list`, `prematch`, `tests/test_japan_market.gd` |
| Transfer windows JPN summer 29 Jun–16 Sep, winter 1 Feb–3 Mar | existing transfer hub | `transfers_08`, `transfers_02` |
| Picker tabs read JPN / JPN2 / EMPC / LEVC | #2378 `NARROW_LABELS` | `table_j1` |

## Screens

![wizard](images/issue-2284-wizard.png)
![hub](images/issue-2284-hub.png)
![J1 table](images/issue-2284-table_j1.png)
![J1 table phone](images/issue-2284-phone_table_j1.png)
![J1 rules](images/issue-2284-rules_j1.png)
![J1 rules notes](images/issue-2284-rules_j1_notes.png)
![J2 table](images/issue-2284-table_j2.png)
![J2 rules](images/issue-2284-rules_j2.png)
![J2 rules notes](images/issue-2284-rules_j2_notes.png)
![cups](images/issue-2284-cups.png)
![Emperor's Cup](images/issue-2284-cup_empc.png)
![Emperor's Cup bracket](images/issue-2284-bracket_empc.png)
![Levain Cup](images/issue-2284-cup_levc.png)
![Levain Cup bracket](images/issue-2284-bracket_levc.png)
![cups phone](images/issue-2284-phone_cups.png)
![transfers August](images/issue-2284-transfers_08.png)
![transfers February](images/issue-2284-transfers_02.png)
![encyclopedia team](images/issue-2284-wiki_team.png)
![encyclopedia squad list](images/issue-2284-wiki_squad_list.png)
![pre-match](images/issue-2284-prematch.png)
![podium](images/issue-2284-podium.png)
![podium play-off](images/issue-2284-podium_playoff.png)
![podium phone](images/issue-2284-phone_podium.png)

## Known, not in scope

- Encyclopedia team page sticky header overlaps the first table row while scrolled (pre-existing, all leagues).
- Round names such as "1st Round - Second Round" come from the cup data.
