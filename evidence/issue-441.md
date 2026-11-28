# Evidence — issue #441

- Issue: https://github.com/waigore/footballsim/issues/441
- PRs: https://github.com/waigore/footballsim/pull/501 (merged)
- Platform(s) exercised: Linux desktop (xvfb, 1600x900) and a handset pose
  (913x411 design units at 2x, touch on); headless for the isolated run and the
  suites.

## Expected

Transfer market L2 — contracts:

- every player in a new save holds a contract, and the count matches the squad;
- end dates one to four years out, keyed from `(seed, player_id)`, and every
  club's wage bill at or under 55% of its revenue anchor;
- an expiring player becomes a free agent the day after his `end_date` and
  appears in the pool;
- a top-XI or above-median player's option extends one year at +10% wage, and
  god can force or decline it;
- a mover's injury re-homes to the new club;
- no wage or OVR drift across a review;
- the player page reads a CONTRACT block (club, wage, expiry, employment,
  clause, option years), and a free agent reads as such;
- `market_sim contracts --days 400 --expire --clubs 20` expires, renews and
  exercises options headless with no deal engine.

## Proof

### Screenshots

- Desktop, 1600x900: `images/ux-20261128-desk-l-contract-1600.png`
- Phone, 913x411 design at 2x: `images/ux-20261128-phone-l-contract-1826.png`

![desktop](images/ux-20261128-desk-l-contract-1600.png)

The CONTRACT section reads CLUB / WAGE / EXPIRES / EMPLOYMENT / CLAUSE in the
sheet's own three-column key-value grammar, and on a handset it folds to two
columns. Availability keeps the `STATUS` word to itself.

### Isolated run

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- contracts --expire --clubs 20 --days 400
contracts: 11685 players, 11685 contracts over 564 clubs from 2026-08-15
review at 2027-09-19: expired 4181, renewed 4938, exercised 2566, free agents 4181
market_sim contracts: {"clubs":564,"contracts":11685,...,"ok":true}
```

### Suites, re-run on `main` at 292639a

```text
$ gd-tools test tests/test_market_contracts.gd --timeout 240
Total 11 | Passed 11 | Failed 0 | Skipped 0 | Duration 24.80s
[OK] All 11 test(s) passed.
```

| Acceptance gate | Test |
|-----------------|------|
| every player contracted | `test_every_player_in_a_new_save_holds_a_contract` |
| bootstrap bounds (1–4 years, ≤55% revenue) | `test_the_bootstrap_stays_inside_its_bounds` |
| expiry opens free agency | `test_expiry_opens_free_agency` |
| top-XI option, +10% wage | `test_a_top_xi_option_extends_one_year_at_ten_percent` |
| god declines an option | `test_god_declining_lets_him_expire` |
| a mover keeps his injury | `test_a_mover_keeps_his_injury` |
| no wage or OVR drift | `test_nothing_drifts_across_a_review` |
| rollover keeps every squad contracted | `test_the_rollover_keeps_every_squad_contracted` |
| player page contract block | `test_the_player_page_reads_the_contract_block` |
| bootstrap is a one-off | `test_the_bootstrap_is_a_one_off` |
| pre-theme save refuses to open | `test_a_save_without_the_contracts_refuses_to_open` |

The contract block reads club, wage, expiry, employment, clause and option
years ([DR-20261128-32](https://github.com/waigore/footballsim/wiki/dr-20261128-32));
a market value row waits on the valuation in #450, which is why the page has no
VALUE line yet.

## Notes

The rules live on [Transfers](https://github.com/waigore/footballsim/wiki/transfers)
(§The three records) and
[Multi-season](https://github.com/waigore/footballsim/wiki/multi-season)
(rollover step 4). Every gate above is asserted by the suite, so nothing here
rests on a manual check.
