# Evidence — issue #597

- Issue: https://github.com/waigore/footballsim/issues/597 (#574 container)
- PR: #639
- Platform(s) exercised: Linux headless (Godot 4.7.2, gd-tools, `market_sim` CLI)

## Expected

- A domestic league still pays its place curve at season end, now as exactly one
  `kind=prize` line tagged `PL:<place>`, with `LL2` reading its own named pool.
- A domestic cup and a supercup pay a round pot the day the round settles, split
  between the clubs that played it, plus the champion share to the winner, tagged
  `FAC:R1` and `FAC:champion`.
- UEFA pays a league-phase place curve at phase end (`UCL:place:<n>`), a flat win
  bonus after each league-phase win (`UCL:win:<fixture>`) and a pot as each
  knockout round settles (`UCL:R16`). A draw pays no win bonus.
- No competition posts a TV twin line, and no crown pays twice.
- The podium names the money each crown paid and omits a competition that paid
  nothing.

## Proof

### Isolated walk

```text
$ tools/market_sim.sh prize
prize: league paid 20, cup round 80, supercup 2, UEFA place 4, win 1
  PL:1                 1 line(s)  £120,000,000
  PL:2                 1 line(s)  £117,000,000
  ...
  PL:20                1 line(s)  £63,000,000
  duplicate crowns 0; competition TV twin lines 0
market_sim prize: ok=true isolated=true
```

Exit 0: all four shapes paid, every crown is one line, nothing duplicated and no
competition TV twin line remains.

### Suite

```text
$ gd-tools test tests/test_market_prize.gd
[OK] All 12 test(s) passed.   (14.3s)
```

`tests/test_market_prize.gd` covers: the league place curve paying one tagged
line per club with the champion above the bottom club, the named `LL2` pool, the
cup round pot shared evenly between the clubs that played it, a settle that pays
once however often it runs, the champion share, the supercup's own pool, the UEFA
win bonus (none for a draw, none twice), the league-phase place curve, the podium
reading what was paid and omitting what was not, and no crown paying two lines.

```text
$ gd-tools test tests/test_market_finance.gd
[OK] All 16 test(s) passed.
```

The money suite still passes with the TV twin line gone: the ledger shape, the
season end curve and the isolated ledger walk are unchanged in what they assert.

```text
$ gd-tools test tests/test_league_cups.gd tests/test_cup_season.gd
[OK] All 18 test(s) passed.
```


## Screens

The league hub (the surface the podium sheet rides) and the season-complete
podium, both captured from this build at 1600x900 under `xvfb-run`:

![League hub](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-597-league-hub-1600.png)

![Podium naming the champion's prize](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-597-league-podium-1600.png)

The podium reads `£120.0M` beside the champion's 89 points: that is the
`PL:1` line the season-complete settle booked, not a computed display value.

## Notes

- `MarketPrize` owns every amount from `data/market_rules.json` §`prize`;
  `LeaguePrizeSettle` owns the shape decision and the participant list, because
  the market package may not read competition rules (`market = ["shared"]` in
  `tools/arch_sim_packages.toml`).
- The podium's prize reads the ledger, so it can never promise money that was not
  booked.
