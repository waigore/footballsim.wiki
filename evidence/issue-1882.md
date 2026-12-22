# Evidence — issue #1882

- Issue: https://github.com/waigore/footballsim/issues/1882
- Parent: https://github.com/waigore/footballsim/issues/1878
- PRs: [#2128](https://github.com/waigore/footballsim/pull/2128), [#2130](https://github.com/waigore/footballsim/pull/2130), [#2133](https://github.com/waigore/footballsim/pull/2133), [#2136](https://github.com/waigore/footballsim/pull/2136) (merged), [#2143](https://github.com/waigore/footballsim/pull/2143) (merged)
- Platform(s) exercised: headless gd-tools + constraints lint (macOS), CI tier 1 (Linux), desktop 1600×900 and phone 914×411 xvfb captures (Linux; re-shot 22 Dec 2026), ux-vlm encyclopedia capture

## Expected

Turkey appears on every nation, league, cup, Super Cup, Europe and
registration surface at peer-nation parity: the New League floor and cups
choices, table bands and RULES captions for the TFF Art. 9 head-to-head and
the 1. Lig ladder, the 54-club Türkiye Kupası bracket, the January four-team
Süper Kupa sheet with its `FIELD` source line and both neutral semi-final
venues, live Turkish clubs in Europe and the encyclopedia, and foreign-list
(`28` / `14 (10+4)` / `8 (6+2)` / Turkish floor), `TL1` six-on-pitch and
Season 1 cup exemption cues where lists and lineups are managed.

## Proof

### Rules, bands and captions (PR #2128)

`CompetitionProjectionRules` gives `TSL` and `TL1` the TFF Art. 9 chain
(`POINTS › HEAD-TO-HEAD POINTS › HEAD-TO-HEAD GOAL DIFFERENCE ›
HEAD-TO-HEAD GOALS FOR › GOAL DIFFERENCE › GOALS FOR › FORFEIT LOSSES ›
CLUB NAME`); `CompetitionProjectionDomestic` labels the 1. Lig ladder
`PROMOTION PLAY-OFF · QUARTER-FINALS` with the Atatürk final note and reads
the closed floor as `RELEGATED` without a provisional flag. Table bands
follow the rules: `TSL` shows UCL/UEL/UECL/relegation and `TL1`
promotion/play-off/relegation.

### Registration cues (PR #2128)

`WikiRegistration` reads the competition slot ceiling (`28`), the foreign
and senior-foreign caps, the Turkish floor and the 1. Lig matchday cap, and
flags the Season 1 cup exemption. The roster shows `FOREIGN x / 14 (10+4)`
and `8 (6+2)`, `DOMESTIC x / 14|18`, `MATCHDAY · MAX 6 FOREIGNERS ON PITCH`
for 1. Lig, and `SEASON 1 CUP EXEMPTION …` in Season 1; homegrown and
association rows are hidden for Turkey. Deal copy and blocking notes cover
`foreign_cap`, `senior_foreign_cap` and `domestic_min`.

### Squad-list ceiling and Turkish surface captures (PR #2143)

`MarketLists` now reads the competition list ceiling through
`MarketEligibility.slots` (`28` for `TSL`/`TL1`, `25` default) and skips the
homegrown floor where it does not apply (`homegrown_applies`: Turkey and
Greece). A legal 26–28 player Turkish list no longer reads over the ceiling in
the SQUAD LIST section or player repair prompts, and the SQUAD LIST view hides
the HOMEGROWN row for Turkey; `registrable`, projection, list submission and
academy promotion follow the same cap.

Screenshots were captured from a generated `TSL` + `TL1` season with the
`TK`/`TSK` cups and UEFA on, at 1600×900 desktop and 914×411 phone poses. The
surfaces flagged in review were re-shot on 22 Dec 2026 on the same kind of
save, dated 23 July 2026 with the Europa League second qualifying round drawn:
the Transfer Hub shows Turkey's TFF window row (`TURKEY · OPEN · CLOSES
2026-09-12`); the Europe screens show the live Europa League Q2 tie Vojvodina
vs Beşiktaş (both the hub's Tonight list and the qualifying board); and the
club pages open cleanly with no overlay, showing `SLOTS 16 / 28` for both
clubs, the foreign quotas `0 / 14 (10+4)` (Süper Lig) and `0 / 8 (6+2)` (1.
Lig), the 1. Lig `MATCHDAY · MAX 6 FOREIGNERS ON PITCH` row, and the `SEASON 1
CUP EXEMPTION` note, with the HOMEGROWN row absent from SQUAD LIST.

| Surface | Desktop | Phone |
|---------|---------|-------|
| New League wizard (Turkey, TSL/TL1) | ![desktop](images/issue-1882-wizard-1600.png) | ![phone](images/issue-1882-wizard-phone.png) |
| Süper Lig table | ![desktop](images/issue-1882-table-tsl-1600.png) | ![phone](images/issue-1882-table-tsl-phone.png) |
| 1. Lig table | ![desktop](images/issue-1882-table-tl1-1600.png) | ![phone](images/issue-1882-table-tl1-phone.png) |
| Süper Lig Rules | ![desktop](images/issue-1882-rules-tsl-1600.png) | ![phone](images/issue-1882-rules-tsl-phone.png) |
| 1. Lig Rules | ![desktop](images/issue-1882-rules-tl1-1600.png) | ![phone](images/issue-1882-rules-tl1-phone.png) |
| Türkiye Kupası bracket | ![desktop](images/issue-1882-kupa-bracket-1600.png) | ![phone](images/issue-1882-kupa-bracket-phone.png) |
| Süper Kupa sheet (neutral venues) | ![desktop](images/issue-1882-super-kupa-1600.png) | ![phone](images/issue-1882-super-kupa-phone.png) |
| Europe hub (Tonight includes Vojvodina vs Beşiktaş) | ![desktop](images/issue-1882-europe-1600.png) | ![phone](images/issue-1882-europe-phone.png) |
| Europe — Europa League Q2 ties | ![desktop](images/issue-1882-europe-stage-1600.png) | ![phone](images/issue-1882-europe-stage-phone.png) |
| Transfer Hub (Turkey TFF window row) | ![desktop](images/issue-1882-transfers-1600.png) | ![phone](images/issue-1882-transfers-phone.png) |
| Club SQUAD LIST — Süper Lig (Alanyaspor, 16 / 28, no HOMEGROWN row) | ![desktop](images/issue-1882-squad-list-1600.png) | ![phone](images/issue-1882-squad-list-phone.png) |
| Club SQUAD LIST — 1. Lig (Adana Demirspor, 16 / 28, no HOMEGROWN row) | ![desktop](images/issue-1882-squad-list-tl1-1600.png) | ![phone](images/issue-1882-squad-list-tl1-phone.png) |
| Club REGISTRATION — Süper Lig (foreign 14 (10+4), domestic floor, Season 1 cup exemption) | ![desktop](images/issue-1882-registration-1600.png) | ![phone](images/issue-1882-registration-phone.png) |
| Club REGISTRATION — 1. Lig (foreign 8 (6+2), domestic floor, matchday 6-on-pitch cap, Season 1 cup exemption) | ![desktop](images/issue-1882-registration-tl1-1600.png) | ![phone](images/issue-1882-registration-tl1-phone.png) |

### Super Kupa venues (PRs #2130, #2136)

`CupHosting.venue_for` gives the two semi-finals their own neutral venues
(`Konya Büyükşehir Stadium`, `Gaziantep Stadium`); `LeagueCupState.bracket`
tags each tie, `WikiCup.draw_note` names both on the cup page, and
`MatchVenue` plus `MatchBenchRules` resolve the second tie's venue from its
fixture id for the briefing and HUD. The final stays at the Atatürk Olympic
Stadium.

### Cup pool rebuild and FIELD line (PR #2133)

`TurkeyCupPools.rebuild` runs with the season rollover: it writes the
16 stub / 20 1. Lig / 18 Süper Lig Türkiye Kupası entrants and the
four-club Süper Kupa field, and merges their `cup_pools` entries so the
sheet shows `FIELD  <club> · TSL 1ST …`.

![Encyclopedia — Turkish Süper Lig](images/ux-pr2128-encyclopedia.png)

### Checks

```text
$ gd-tools test tests/test_turkey_ux.gd
3 passed, 0 failed

$ gd-tools test tests/test_turkey_cup_ux.gd tests/test_league_cups.gd
26 passed, 0 failed

$ gd-tools test tests/test_turkey_cup_pools.gd
1 passed, 0 failed

$ gd-tools test tests/test_turkey_ux.gd tests/test_turkey_registration.gd
20 passed, 0 failed

$ impacted suites: test_academy_promotion, test_attributes, test_greece_non_eu,
  test_greece_registration_ui, test_league_interest_sagas, test_market_contracts,
  test_market_registration, test_market_ui, test_squad_list, test_squad_quota,
  test_turkey_registration, test_turkey_ux, test_wiki_season, test_youth_intake
293 passed, 0 failed
```

CI tier 1 passed on each PR (patch coverage 91% on #2128; 251, 109, 55 and
231 impacted tests respectively) and the `ux-vlm` encyclopedia capture
matched Evidence.

## Notes

Peer-parity surfaces already generic: New League wizard floor/cup choices
(`LeagueTiers`/`LeagueCup`), encyclopedia clubs (seed), Transfer Hub `TUR`
window rows (`test_market_windows`) and Europe picks/entries (`TUR` mapped
in #2106, `test_turkey_europe`). Season one's Super Kupa `FIELD` line is
populated when the rollover rebuilds pools, matching the peer supercups.
