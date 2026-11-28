# Evidence — issue #446

- Issue: https://github.com/waigore/footballsim/issues/446
- Platform(s) exercised: macOS desktop and a handset pose (the player page's
  TRANSFER block, unchanged grammar); headless for the suites and the isolated
  run.

## Expected

Transfer market L7 — clauses, sell-ons, agents and solidarity:

- a fee at or above the release clause signs **without seller consent**; a fee
  below it still needs consent;
- a second permanent sale pays the former club the agreed sell-on, exactly;
- agent fee and signing bonus post to the ledger and appear on the inspector;
- solidarity spreads 5% of the fee over `player_history` spells aged 12–23 and
  the shares sum to 5%;
- training compensation is charged on a first professional move only;
- a seeded player has `homegrown_club_id` at his seed club and no invented
  spells (bootstrap fiction);
- `market_sim clauses` computes the clause, sell-on, agent, bonus and
  solidarity with no deal engine loaded.

## Proof

### Isolated run

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- \
    clauses --fee 40m --clause 35m --sell-on 10 --solidarity
fee 40000000, clause 35000000, clause met true
sell-on {"amount":4000000,"club_id":"ENG-LIV1","rate":0.1},
solidarity 1 shares, training {}
market_sim clauses: {"buyer_cost":45000000,"clause":35000000,"clause_met":true,
"fee":40000000,"ok":true,"sell_on":{"amount":4000000,"club_id":"ENG-LIV1","rate":0.1},
"solidarity":[{"amount":2000000,"club_id":"ENG-ARS1"}],"training":{}}
```

The ten-percent sell-on is 4.0M on a 40M fee; the five-percent solidarity is
2.0M; the buyer cost is fee + agent + bonus + the attributed shares.

### Suites

`tests/test_market_clauses.gd` (9 tests) pins the clause consent, the sell-on,
the agent and bonus ledger lines, the solidarity split and its 5% sum, training
on a first move only, the bootstrap fiction, the inspector extras and the verb.
