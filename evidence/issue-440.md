# Evidence — issue #440

- Issue: https://github.com/waigore/footballsim/issues/440
- PRs: https://github.com/waigore/footballsim/pull/491 (merged;
  https://github.com/waigore/footballsim/pull/531 adds the remaining gates)
- Platform(s) exercised: Linux desktop (xvfb, 1600x900) and a handset pose
  (913x411 design units at 2x, touch on); headless for the isolated run and the
  suites.

## Expected

Transfer market L1 — a save runs past its first podium:

- one save runs season 1 and season 2, and season 1's table still reads;
- `league_player_stat` keyed `(player_id, competition_id, club_id)` and
  `season_index` on every season table;
- `SeasonSettle.apply` is idempotent, and building the summary mutates no row;
- retirement at 35+ with chance `0.4 + 0.15 × (age − 35)`, certain at 40, with
  OVR static across the rollover;
- season 2 fixtures, cups, UEFA pools, generated windows and the finished
  season's prize money, with `season_label` and `season_index` bumped together;
- NEW SEASON on the podium, mouse and touch;
- a pre-theme save refuses to open with the new-save message and writes nothing;
- both advance paths route through `LeagueClock.move`, and the market tick fires
  on both;
- `market_sim season` runs two rollovers headless and a repeated run changes
  nothing.

## Proof

### Screenshots

Season 1's podium, desktop: the caption names the save and `2026-27`, and
NEW SEASON sits beside TABLE and MAIN MENU.

![season one podium on desktop](images/season_rollover_podium_desktop.png)

The same podium in the handset pose — three thumb-sized doors, no overlap.

![season one podium on a phone](images/season_rollover_podium_phone.png)

NEW SEASON pressed: season 2 opens on 21/08/2027, gameweek one, `0 OF 380
PLAYED`, with the promoted clubs in the top flight.

![season two hub on desktop](images/season_rollover_hub_desktop.png)

![season two hub on a phone](images/season_rollover_hub_phone.png)

### Isolated run

`godot --headless --path . --script res://tools/market_sim.gd -- season
--seasons 3 --seed 7001` — three seasons, three rollovers, and the season 0
archive printed at the end. A second run of the same seed writes the same
fingerprints (`784079412`, `1346975321`, `3125692451`), so the rollover is
deterministic.

```text
season 0: clubs 20, players 316, retired 318, next 2027-28 from 2027-08-21
season 1: clubs 20, players 307, retired 408, next 2028-29 from 2028-08-19
season 2: clubs 20, players 284, retired 490, next 2029-30 from 2029-08-18
archive:
  ENG-MCI1  1 PL    93 pts  Manchester City
  ENG-LIV1  2 PL    85 pts  Liverpool
  ENG-ARS1  3 PL    81 pts  Arsenal
  ENG-CHE1  4 PL    70 pts  Chelsea
  ENG-NFO1  5 PL    70 pts  Nottingham Forest
  ENG-MUN1  6 PL    68 pts  Manchester United
  ENG-AVL1  7 PL    62 pts  Aston Villa
  ENG-BOU1  8 PL    59 pts  AFC Bournemouth
  ENG-TOT1  9 PL    57 pts  Tottenham Hotspur
  ENG-NEW1 10 PL    56 pts  Newcastle United
  ENG-CRY1 11 PL    54 pts  Crystal Palace
  ENG-FUL1 12 PL    49 pts  Fulham
  ENG-BRE1 13 PL    49 pts  Brentford
  ENG-BHA1 14 PL    48 pts  Brighton & Hove Albion
  ENG-LEE1 15 PL    40 pts  Leeds United
  ENG-EVE1 16 PL    33 pts  Everton
  ENG-SUN1 17 PL    28 pts  Sunderland
  ENG-HUL1 18 PL    26 pts  Hull City
  ENG-IPS1 19 PL    23 pts  Ipswich Town
  ENG-COV1 20 PL    22 pts  Coventry City
```

### Suites

`tests/test_season_rollover.gd` pins every gate above: the season-scoped schema
(including the contract and finance tables), the byte-identical repeated settle,
the pure summary build, the retirement formula, static OVR, the two-season
archive, the third-season rollover, the cup redraw with shifted dates, both
advance paths and the market tick, the podium door on both layouts, the door
landing on the hub with season two's calendar and label, the season's prize
curve and its generated windows, the headless two-rollover run repeating itself,
the refused old save and the refused unfinished rollover.

```text
gd-tools test tests/test_season_rollover.gd
[OK] All 21 test(s) pass.
```

## Notes

- What L1 lands: the season-scoped schema and archives, one settle step, the
  ordered rollover (settle → archive → age and retire → rebuild fixtures and
  rules → regenerate cup and UEFA pools → bump the label and clock), the clock
  seam and the podium door.
- Contracts (#441), club money and prize (#442) and the windows (#443) have
  since landed in the rollover it was ordered for: expiry and free agency, the
  prize curve and the rolled balances, and each season's own generated windows.
  Youth intake (L13/#451) and the ledger across seasons (L17/#454) are still
  their own levels.
- Cups and UEFA keep their frozen access list; each rollover shifts the round
  dates by a year and redraws the pools from the applied pyramid, and clears the
  previous season's drop routing.
- A rolled-over season opens with a clean treatment room: no injury or
  suspension carries over. Wiki: [Multi-season](multi-season).
