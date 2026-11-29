# Evidence — issue #451

- Issue: https://github.com/waigore/footballsim/issues/451
- PRs: https://github.com/waigore/footballsim/pull/548 (merged)
- Platform(s) exercised: macOS arm64 (Godot 4.7.2) — desktop at 1600x900 and a
  handset pose at 914x411; headless for the isolated run and the suites.

## Expected

Transfer market L13 — youth intake and retirement:

- every club gains 2–8 youth at each rollover;
- each youth is 16–18, homegrown at his club, U21-exempt and on a three-year
  contract;
- age 40 always retires, and the 35+ rate matches `0.4 + 0.15 × (age − 35)`;
- a fixed seed produces the same names;
- after intake no club exceeds its list;
- a generated player can be signed like any other;
- `market_sim youth --seasons 3 --clubs 20` generates intake and retires players
  with no deal engine loaded;
- a new season shows youth in squads and retired players gone.

## Proof

### Screenshots

Arsenal's squad after intake, desktop. Rows 19–25 are the seven generated youth
(`M. Doyle`, `A. Shaw`, `K. Hughes`, `O. Palmer`, `M. Grant`, `B. Walker`,
`J. Hughes`); the registration block below reads `18 / 25` slots and `25 / 8`
homegrown, so the boys sit inside the list and count as homegrown.

![Arsenal squad with youth rows on desktop](images/youth-20261129-squad-1600.png)

The same youth rows on a handset pose — readable at 914x411, rows 19–24.

![Arsenal youth rows on a phone](images/youth-20261129-squad-phone-914.png)

### Intake shape (from the shot run)

```text
INTAKE ok=true clubs=20 players=130
YOUTH Y0-ENG-ARS1-02 A. Shaw age=16 ovr=74 homegrown=ENG-ARS1
YOUTH Y0-ENG-ARS1-01 M. Doyle age=16 ovr=72 homegrown=ENG-ARS1
YOUTH Y0-ENG-ARS1-07 J. Hughes age=16 ovr=66 homegrown=ENG-ARS1
YOUTH Y0-ENG-ARS1-06 B. Walker age=16 ovr=64 homegrown=ENG-ARS1
YOUTH Y0-ENG-ARS1-05 M. Grant age=17 ovr=71 homegrown=ENG-ARS1
YOUTH Y0-ENG-ARS1-04 O. Palmer age=18 ovr=69 homegrown=ENG-ARS1
YOUTH Y0-ENG-ARS1-03 K. Hughes age=18 ovr=67 homegrown=ENG-ARS1
```

Seven youth for Arsenal (inside the 2–8 band), ages 16–18, each homegrown at the
club, with a tiered OVR.

### Isolated run — no deal engine

`godot --headless --path . --script res://tools/market_sim.gd -- youth
--seasons 3 --clubs 20` runs three seasons of ageing, retirement and intake
without loading the market AI or deal engine.

```text
season 0 at 2026-08-15: retired 238, intake 130 over 20 clubs
season 1 at 2027-08-15: retired 364, intake 135 over 20 clubs
season 2 at 2028-08-15: retired 495, intake 130 over 20 clubs
market_sim youth: {"ages":{"max":38,"min":3},"clubs":20,"over_40":0,"ok":true,
"seasons":3,"seed":7051,"names":["H. Bennett","C. Mills","C. Sutton","A. Walsh",
"H. Shaw","K. Mills","C. Palmer","F. Grant","B. Barnes","J. Hart","L. Booth","F. Reid"]}
```

Intake is 130–135 players over 20 clubs each season, no player is left over 40
(`over_40: 0`), and a second run of the same seed prints the same names.

### Retirement rule

`SeasonAgeing.chance` returns `1.0` at 40 and `0.4 + 0.15 × (age − 35)` from 35
(`scripts/sim/league/season_ageing.gd`). `retire` releases the player, his
contract and every registration.

### Tests

- `gd-tools test tests/test_youth_intake.gd` — 9/9. Pins the 2–8 intake per
  club, the 16–18 / homegrown / three-year / U21-exempt shape, the list ceiling,
  the seed-repeated names, a generated player signing a move, the certain-at-40
  retirement freeing the contract and registration, the rollover running intake
  after the review, the isolated run repeating its names, and the list helpers.
- `gd-tools test tests/test_season_rollover.gd` — 29/29. The rollover suite rides
  the intake and retirement path.

## Notes

The rules home is [Youth intake](youth-intake) and [Multi-season](multi-season);
the retirement and no-development decision is [DR-20261128-25](dr-20261128-25),
the sandbox verb is [DR-20261128-31](dr-20261128-31). Code lives under
`scripts/sim/market/`, the name pool in `data/youth_names.json`, the verb in
`tools/market_sim/youth.gd`.
