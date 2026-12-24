# Evidence — issue #2360

- Issue: https://github.com/waigore/footballsim/issues/2360 (container https://github.com/waigore/footballsim/issues/2356)
- PRs (all merged): [#2511](https://github.com/waigore/footballsim/pull/2511) labels and rules-sheet chips/notes, [#2513](https://github.com/waigore/footballsim/pull/2513) projection and dynamic bands, [#2514](https://github.com/waigore/footballsim/pull/2514) table bands, legend and split dividers
- Rules: [DR-20261223-01](dr-20261223-01); wiki work on #2357
- Platform(s) exercised: desktop 1600×900, phone 390×844/411×914 design space; macOS Godot 4.7 local captures and Linux headless Godot 4.7 CI

## Expected

Show Denmark on every nation, league, play-off, cup and Europe surface at parity with
peer nations: the New League wizard Europe block, `DSL` and `DSL2` league tables with
split dividers and dynamic play-off bands, the `RULES` sheet with tiebreak, 6/6 split,
continental berths and what-if chips, the End-of-Season European play-off block, the
DBU Pokalen bracket with two-legged QF/SF and Parken final, Europe, encyclopedia and
Transfer Hub windows.

## Proof

### Tests

```text
$ gd-tools test tests/test_denmark_ux.gd
[OK] 7 passed

$ gd-tools test tests/test_shots_catalogue.gd
[OK] 4 passed
```

Assertions cover the Danish encyclopedia/picker labels, the table legend and play-off
bands (3rd/7th, shifting 4th and 8th with the cup winner, cup-off 4th), the locked and
unlocked `CHAMPIONSHIP / QUALIFICATION` and `PROMOTION / RELEGATION` dividers, the RULES
chips (`ECL PLAY-OFF` and `DBU POKALEN`), the projected host/guest outcomes and the
Danish floor picker.

### Desktop screenshots

![Denmark wizard](images/denmark_wizard.png)
![Denmark hub](images/denmark_hub.png)
![3F Superliga table](images/denmark_table_dsl.png)
![Betinia Liga table](images/denmark_table_dsl2.png)
![Superliga rules](images/denmark_rules.png)
![Superliga rules play-off what-if](images/denmark_rules_playoff.png)
![DBU Pokalen hub](images/denmark_cups.png)
![DBU Pokalen round](images/denmark_cup_round.png)
![DBU Pokalen bracket](images/denmark_cup_bracket.png)
![Europe hub](images/denmark_europe.png)
![Denmark summer window](images/denmark_transfers_summer.png)
![Denmark winter window](images/denmark_transfers_winter.png)
![Season podium](images/denmark_podium.png)
![Season podium play-off](images/denmark_podium_playoff.png)
![Denmark encyclopedia](images/denmark_wiki_league.png)

### Mobile screenshots

![Phone table](images/denmark_phone_table.png)
![Phone rules](images/denmark_phone_rules.png)
![Phone podium](images/denmark_phone_podium.png)

### UX catalogue screens (live captures)

| screen | evidence URL |
|---|---|
| league-hub | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2360a-league-hub.png |
| league-rules | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2360a-league-rules.png |
| league-table | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2360c-league-table.png |
| encyclopedia | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2360a-encyclopedia.png |

The live captures come from `--theme=ux_catalogue_shots` (the affected screens above) and their SHA-256 matches the `shots/ux_vlm/<screen>.png` captures uploaded by CI.

## Notes

The surface proofs are the `tools/shots/scenarios/league.gd` `denmark_shots` scenario
(18 desktop/phone captures) and the UX tests above; the shared rules and the new
`C-GEOM-27` wording live under [Season-geometry-constraints](../Season-geometry-constraints).
