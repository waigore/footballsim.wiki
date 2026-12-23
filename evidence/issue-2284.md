# Evidence — issue #2284

- Issue: https://github.com/waigore/footballsim/issues/2284 (container https://github.com/waigore/footballsim/issues/2279)
- PRs (squash; split three ways to keep tier-1 under the shard budget, plus one review-fix PR):
  - https://github.com/waigore/footballsim/pull/2387 (merged) — review fixes: podium above its footer, Japan transfer stills
  - https://github.com/waigore/footballsim/pull/2386 (merged, shared with #2261) — tiebreak wrap and podium below the header on every league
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

## Revision 2 — review gaps

The first review found three gaps. All are fixed on `main`: the tiebreak wrap and the podium-below-header fix landed through https://github.com/waigore/footballsim/pull/2386, and the podium footer and Japan transfer stills through https://github.com/waigore/footballsim/pull/2387.

| Gap from review | Fix | Proof |
|-----------------|-----|-------|
| J1 and J2 RULES cut the tiebreak line at `FEWEST FAIR PLAY POINTS › SEE` | The tiebreak order now wraps at each step, so `SEEDED LOTS` shows on a second line (#2386) | `r2-rules_j1`, `r2-rules_j2`, `tests/test_league_rules_ui.gd` |
| Season Complete podium hid the J1 heading, `CHAMPIONS` and points under the header (desktop and phone) | The podium now starts below the header. This was a bug on every podium, including Korea (#2386) | `r2-podium`, `r2-phone_podium`, `tests/test_ui_podium_body.gd` |
| Phone podium rows ran behind TABLE / MAIN MENU / NEW SEASON | The podium scroll window now stops above the footer buttons (#2387; `tests/test_league_surface.gd`) | `r2-phone_podium_end` |
| Transfer stills stopped at Italy | Both stills scroll to the Japan row: summer is open and closes 16 Sep 2026; winter is open and closes 3 Mar 2027 | `r2-transfers_08`, `r2-transfers_02` |
| The Evidence index left out #2284 | Added to the index | [Evidence](../Evidence) |

Captured with `tools/shots/run.gd --theme=japan_shots` (seed 2279) at 1600×900 under xvfb.

![J1 rules, tiebreak wrapped](images/issue-2284-r2-rules_j1.png)
![J2 rules, tiebreak wrapped](images/issue-2284-r2-rules_j2.png)
![podium, J1 heading visible](images/issue-2284-r2-podium.png)
![phone podium, top](images/issue-2284-r2-phone_podium.png)
![phone podium, end above the footer](images/issue-2284-r2-phone_podium_end.png)
![transfers August, Japan open](images/issue-2284-r2-transfers_08.png)
![transfers February, Japan open](images/issue-2284-r2-transfers_02.png)

## Known, not in scope

- Encyclopedia team page sticky header overlaps the first table row while scrolled (pre-existing, all leagues).
- Round names such as "1st Round - Second Round" come from the cup data.
