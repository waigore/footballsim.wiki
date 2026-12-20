# Evidence — issue #1882

- Issue: https://github.com/waigore/footballsim/issues/1882
- Parent: https://github.com/waigore/footballsim/issues/1878
- PRs: [#2128](https://github.com/waigore/footballsim/pull/2128), [#2130](https://github.com/waigore/footballsim/pull/2130), [#2133](https://github.com/waigore/footballsim/pull/2133), [#2136](https://github.com/waigore/footballsim/pull/2136) (all merged)
- Platform(s) exercised: headless gd-tools + constraints lint (macOS), CI tier 1 (Linux), ux-vlm encyclopedia capture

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
