# Evidence — issue #1906

- Issue: https://github.com/waigore/footballsim/issues/1906
- Container: https://github.com/waigore/footballsim/issues/1902
- PRs: https://github.com/waigore/footballsim/pull/2249 (merged)
- Platform(s) exercised: desktop xvfb capture harness (1600x900) plus headless suites. The layouts are the shared container/anchor UI, so mobile uses the same scenes; mobile hardware was not exercised.

## Expected

Poland appears on every nation, league, cup, Europe and Transfer Hub surface its peers use. The `PL1` play-off result, the 64-club `PP` bracket and the August `SPP` sheet are readable, and no critical UX relies on hover.

## Proof

- **Wizard**: Poland cascades `EKSTRAKLASA · 1 LEAGUE` / `I LIGA · 2 LEAGUES`, with the CUPS toggle.
- **Tables**: the tabs read `POL` / `POL2`. `EKS` has UCL, UEL, UECL and REL bands; `PL1` has UP, PLO (3rd–6th) and REL.
- **Rules**: the tie-break row reads the PZPN head-to-head chain, with "PZPN HEAD-TO-HEAD · NO DECIDER MATCH".
- **Cups**: the hub lists Puchar Polski and Superpuchar Polski. The PP round shows 32 first-round ties (AET and penalty marks), and the bracket scrolls R1 to the final.
- **Superpuchar**: the season-two sheet carries the FIELD line "LECH POZNAŃ · EKS 1ST / RADOMIAK RADOM · PP WINNER", with the champion at home. The encyclopedia page reads LEGS ONE, EXTRA TIME PENALTIES ONLY and "THE LEAGUE CHAMPION HOSTS AT ITS OWN GROUND".
- **Podium**: the I liga section prints "PLAY-OFFS Lechia Gdańsk beat Odra Opole in the final".
- **Transfer Hub**: POLAND reads "OPEN · CLOSES 2026-09-09" in summer and "OPEN · CLOSES 2027-02-27" in winter.
- **Labels**: the picker shows `POL`/`POL2`/`PP`/`SPP`, and the encyclopedia names are `EKSTRAKLASA`, `I LIGA`, `PUCHAR POLSKI`, `SUPERPUCHAR POLSKI`.
- Every surface is tap or click; nothing relies on hover.

### Polish save captures

Captured from `tools/shots/run.gd -- --theme=poland_shots` on a generated Polish save (`EKS` + `PL1` + cups, UEFA on):

| Surface | Capture |
|---------|---------|
| New League wizard | ![wizard](images/ux-issue1906-poland-wizard.png) |
| Poland hub | ![hub](images/ux-issue1906-poland-hub.png) |
| Ekstraklasa table | ![eks](images/ux-issue1906-poland-table-eks.png) |
| I liga table | ![pl1](images/ux-issue1906-poland-table-pl1.png) |
| Rules (PZPN H2H) | ![rules](images/ux-issue1906-poland-rules-h2h.png) |
| Cups hub | ![cups](images/ux-issue1906-poland-cups.png) |
| Puchar Polski R1 | ![round](images/ux-issue1906-poland-cup-round.png) |
| Puchar Polski bracket | ![bracket](images/ux-issue1906-poland-cup-bracket.png) |
| Superpuchar (season one) | ![spp](images/ux-issue1906-poland-super-cup.png) |
| Superpuchar FIELD (season two) | ![field](images/ux-issue1906-poland-super-cup-field.png) |
| Superpuchar encyclopedia | ![page](images/ux-issue1906-poland-super-cup-page.png) |
| Transfers (summer) | ![summer](images/ux-issue1906-poland-transfers-summer.png) |
| Transfers (winter) | ![winter](images/ux-issue1906-poland-transfers-winter.png) |
| Podium | ![podium](images/ux-issue1906-poland-podium.png) |
| Podium (play-off line) | ![playoff](images/ux-issue1906-poland-podium-playoff.png) |

### Tests

```text
$ gd-tools test tests/test_poland_ux_labels.gd tests/test_shots_catalogue.gd \
    tests/test_austria_ux_labels.gd tests/test_league_cup_ui.gd
All 24 test(s) passed.
```
