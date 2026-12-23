# Evidence — issue #2261

- Issue: https://github.com/waigore/footballsim/issues/2261 — UX for the A-League Men: wizard region, finals table, RULES ladder, Finals sheet, Premiers and Champions, Australia Cup, registration readout and transfer windows.
- Container: [#2257](https://github.com/waigore/footballsim/issues/2257) ([evidence/issue-2257](evidence/issue-2257)).
- PRs (merged): #2314 (salary cap), #2330 (finals table bands), #2334 (Australia Cup restored to the cup map), #2349 (podium, Asian places, Finals sheet, neutral cup final), #2350 (encyclopedia visa, roster, cap and marquee readout), #2351 (Asian place geometry proofs), #2362 (`australia_shots` theme), #2369 (FINALS door beside RULES on the table), #2371 (Premiers and Champions on league and club pages), #2376 (winter window and honours stills). Review fixes: #2386 (RULES tie-break order wraps; podium starts below the header bar), #2393 (registration panel reads at least two goalkeepers and shows the salary cap and headroom in A$).
- Platform(s) exercised: desktop 1600×900 and phone layout (touch mode) for the table and podium.

## Expected

An Australia save shows the A-League Men under the Asia-Oceania wizard region; the table shows the six finals bands with no relegation; RULES shows the tie-break ladder and projected Asian places; a FINALS door opens the Finals Series sheet; the season end names the Premiers (top of the table) and the Champions (Grand Final winner) on the podium and in the encyclopedia; the Australia Cup bracket ends at a neutral final; the club and player pages show visa, under-20, roster, salary-cap and marquee rules; the Transfer Hub shows the summer and winter windows.

## Proof

Stills from `tools/shots/run.gd -- --theme=australia_shots` (seed 2257), main plus #2369 and #2376. The RULES and both podium stills were retaken on the #2386 branch after review found the tie-break order cut off and the podium top hidden under the header bar. The club REGISTRATION still was retaken on the #2393 branch (global currency left at GBP) after review found `ONE GOALKEEPER` and a GBP cap.

| Surface | Still |
|---|---|
| Wizard: Australia under Asia-Oceania | ![](images/ux-issue2261-australia-wizard.png) |
| Hub | ![](images/ux-issue2261-australia-hub.png) |
| Table: SF BYE / FINALS bands, no relegation | ![](images/ux-issue2261-australia-table.png) |
| RULES: the full twelve-step tie-break order (wraps onto two lines) and Asian destinations | ![](images/ux-issue2261-australia-rules-pr2386.png) |
| Australia Cup bracket | ![](images/ux-issue2261-australia-cups.png) |
| Australia Cup final at a neutral venue (AAMI Park) | ![](images/ux-issue2261-australia-cup-final.png) |
| Transfer Hub, summer window (24 Jun – 15 Sep) | ![](images/ux-issue2261-australia-transfers.png) |
| Transfer Hub, winter window (12 Jan – 8 Feb) | ![](images/ux-issue2261-australia-transfers-winter.png) |
| Table with the FINALS door | ![](images/ux-issue2261-australia-table-finals-door.png) |
| Finals Series sheet (Grand Final WSW 2–0 Brisbane Roar) | ![](images/ux-issue2261-australia-finals-sheet.png) |
| Phone table | ![](images/ux-issue2261-australia-phone-table.png) |
| Podium: A-LEAGUE MEN heading, CHAMPIONS · GRAND FINAL label, Premiers Wellington Phoenix, Champions Western Sydney Wanderers, Asian places | ![](images/ux-issue2261-australia-podium-pr2386.png) |
| Phone podium | ![](images/ux-issue2261-australia-phone-podium-pr2386.png) |
| League page: PREMIERS AND CHAMPIONS | ![](images/ux-issue2261-australia-wiki-league.png) |
| Champions' club page: HONOURS | ![](images/ux-issue2261-australia-wiki-club-honours.png) |
| Club page: REGISTRATION (roster min 18 · at least 2 goalkeepers, visa 4/5, under-20 0/2, cap A$2.9M / A$3.0M, headroom A$77K, marquee) | ![](images/ux-issue2261-australia-wiki-team-pr2393.png) |
| Marquee player page: CONTRACT | ![](images/ux-issue2261-australia-wiki-player.png) |

### Tests (main @ db9ed179)

```text
$ gd-tools test tests/test_australia_season.gd tests/test_australia_cup.gd tests/test_australia_seed.gd \
    tests/test_australia_visa.gd tests/test_afc_band_geometry.gd tests/test_finals_bracket_geometry.gd \
    tests/test_shots_catalogue.gd --timeout 400 --parallel 4
Total 40  Passed 40  Failed 0  Skipped 0
[OK] All 40 test(s) passed.
```

The FINALS door is covered by `test_a_finals_league_offers_a_finals_door_beside_rules` in `tests/test_ui_table_board.gd` (#2369). Each UI PR also carries ux-vlm CI stills in its body under "UX screenshots".

## Wiki

[Evidence](Evidence), [evidence/issue-2260](evidence/issue-2260), [evidence/issue-2258](evidence/issue-2258).
