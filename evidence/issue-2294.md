# Evidence — issue #2294

- Issue: https://github.com/waigore/footballsim/issues/2294 (container https://github.com/waigore/footballsim/issues/2290)
- PRs (squash, all merged):
  - https://github.com/waigore/footballsim/pull/2434 — New League wizard offers the AFC club competitions toggle
  - https://github.com/waigore/footballsim/pull/2447 — AFC hub with ACLE East/West tables, ACL2 groups, zone/Finals knockouts and AFC Night cards
  - https://github.com/waigore/footballsim/pull/2444 — live AFC qualification bands on J1, K League 1 and A-League Men, Levain byes line
  - https://github.com/waigore/footballsim/pull/2457 — persist live table bands with the league rules
  - https://github.com/waigore/footballsim/pull/2465 — keep league rules and active bands when syncing
  - https://github.com/waigore/footballsim/pull/2463 — split the league UI suite under the per-suite timeout
  - https://github.com/waigore/footballsim/pull/2469 — podium reads all confederation honours; AFC hub and stage QUALIFICATION open ACL Elite / ACL Two rules (merged)
- Platform(s) exercised: desktop 1600×900 and phone 411×914 layouts; Godot 4.7; ux-vlm visual catalogue; gd-tools UI tests

## Expected

Show Asian continental competitions across desktop and mobile: the New League
wizard toggle, the Continental Hub with split East/West ACL Elite tables and
ACL Two groups, regional knockouts and cross-zone Finals brackets, AFC Night
fixture cards, live Asian qualification bands on the domestic tables, Honours
and Finance Ledger prize lines, without horizontal overflow and with ≥44 design
unit touch targets.

## Proof

| Acceptance item | Landed in | Proof |
|-----------------|-----------|-------|
| New League toggle `AFC CLUB COMPETITIONS (2026/27)` (`ADDS ACLE · ACL2`) under Asia-Oceania, default on when any Asia-Oceania nation is active | #2434 `league_wizard_regions.gd`, `data/league_regions.json` | `ux-pr2434-new-league.png`, `ux-pr2434-load-league.png`; `tests/test_afc_ui.gd` |
| AFC hub cards, tonight's AFC fixtures, continue | #2447 `LeagueAfcView`, `LeagueAfcSheet`, `LeagueContinentalHub` | `tests/test_afc_hub_ui.gd` (`test_the_afc_hub_lays_out_both_cards_and_the_nights`) |
| ACL Elite West and East 16-club league tables with top-8 R16 band; ACL Two Groups A–D West and E–H East with top-2 band | #2447 | `tests/test_afc_hub_ui.gd` (`test_the_acle_league_stage_bands_eight_per_zone`, group table test); screenshots below |
| Zone-separated knockouts and cross-zone Finals brackets | #2447 `LeagueAfcTies`, `LeagueAfcStage` | `tests/test_afc_hub_ui.gd` bracket tests; screenshot `league-afc-stage` |
| Asian Night fixture cards | #2447 hub `tonight` + `LeagueContinental.night_label("ACLE") == "AFC NIGHT"` | `tests/test_afc_core.gd`, `tests/test_afc_hub_ui.gd` |
| Live Asian qualification bands replace display-only bands on A-League Men, J1 League and K League 1 | #2444, #2457, #2465 | `tests/test_afc_projection.gd`; `tests/test_afc_ui.gd` |
| ACL Elite and ACL Two trophies in Honours; prize payouts in the Finance Ledger | #2428, #2447 generic honours/ledger readers | `tests/test_afc_finals.gd` (`honours` rows with prize, ledger entries) |
| No horizontal overflow on split tables; touch targets ≥44; no hover-only cues | #2447 phone layout assertions | `tests/test_afc_hub_ui.gd` `_assert_fits` on 390×844; ux-vlm pass |
| Visual-check catalogue and shots cover all new surfaces and pass | #2447 `league-afc`, `league-afc-stage`, `tests/support/afc_mint.gd`, `tools/shots/scenarios/match.gd` | ux-vlm green; screenshots below |

### UI tests on main

```text
$ gd-tools test tests/test_afc_ui.gd tests/test_afc_registration.gd
Total: 7  Passed: 7  Failed: 0  Skipped: 0  Duration: 20.83s
[OK] All 7 test(s) passed.

$ gd-tools test tests/test_afc_hub_ui.gd
Total: 6  Passed: 6  Failed: 0  Skipped: 0  Duration: 4.06s
[OK] All 6 test(s) passed.
```

## Revision — honours and qualification rules

The verification pass left two user-facing gaps, fixed in #2469:

| Gap | Fix | Proof |
|-----|-----|-------|
| Continental Honours read European honours only, so ACL Elite and ACL Two champions never appeared | `LeagueSeasonState.build` and `LeagueSeasonSummary` now use `LeagueContinental.honours(save)` | `tests/test_afc_hub_ui.gd` (`test_the_continental_honours_podium_lists_both_afc_winners`) |
| The AFC hub QUALIFICATION chip opened the wrong competition; the AFC stage chip opened an empty rules screen | `LeagueRulesDoors` resolves the first active AFC competition on `MODE_AFC`/`MODE_AFC_STAGE`; `CompetitionProjectionRules` and `CompetitionProjection` describe and project ACLE/ACL2 (rounds, zone notes, 36 and 31 entrants) | `tests/test_afc_hub_ui.gd` (`test_the_qualification_door_opens_the_afc_rules`, `test_the_afc_rules_screen_builds_its_rounds_and_field`); `tests/test_afc_projection.gd` (`test_the_afc_rules_describe_and_project_the_field`, `test_the_afc_rules_stay_valid_when_the_competitions_are_off`) |

```text
$ gd-tools test tests/test_afc_hub_ui.gd tests/test_league_rules_ui.gd tests/test_afc_projection.gd
Total: 32  Passed: 32  Failed: 0  Skipped: 0

$ gd-tools test --parallel 4 tests/test_afc_hub_ui.gd tests/test_afc_projection.gd \
    tests/test_australia_season.gd tests/test_belgium_pyramid.gd \
    tests/test_competition_projection.gd tests/test_competition_projection_rollover.gd \
    tests/test_cup_season.gd tests/test_czech_barrage.gd tests/test_japan_market.gd \
    tests/test_japan_ux.gd tests/test_korea_market.gd tests/test_korea_podium_ux.gd \
    tests/test_league_rules_ui.gd tests/test_league_season.gd tests/test_market_prize.gd \
    tests/test_norway_ux.gd tests/test_portugal_pyramid.gd tests/test_scotland_pyramid.gd \
    tests/test_season_rollover.gd tests/test_turkey_ux.gd
Total: 224  Passed: 224  Failed: 0  Skipped: 0
```

![Competition rules screen](images/ux-pr2469-8824655b-league-rules.png)

## Screens

![New League wizard AFC toggle](images/ux-pr2434-c9f79f79-new-league.png)
![Load League with AFC](images/ux-pr2434-c9f79f79-load-league.png)
![AFC hub](images/ux-pr2447-371e825b-league-afc.png)
![AFC stage tables and brackets](images/ux-pr2447-371e825b-league-afc-stage.png)
![Continental hub](images/ux-pr2447-371e825b-league-hub.png)
![Europe hub after shared hub layout](images/ux-pr2447-371e825b-league-europe.png)
![CONMEBOL hub after shared hub layout](images/ux-pr2447-371e825b-league-conmebol.png)

## Notes

- CONMEBOL and AFC share `LeagueContinentalHub` and `LeagueContinentalDoors`,
  so the shared hub layout screenshots confirm no regression on the other
  continental hub.
- Live Asian table bands are persisted with the league rules since #2457 and
  preserved on sync since #2465.
