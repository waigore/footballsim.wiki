# Evidence — issue #444

- Issue: https://github.com/waigore/footballsim/issues/444
- PR: https://github.com/waigore/footballsim/pull/523
- Platform(s) exercised: macOS desktop (1600x900) and a handset pose
  (913x411 design units at 2x, touch on); headless for the suites and the
  isolated run.

## Expected

Transfer market L5 — the deal engine:

- one state machine (`proposed`, `negotiating`, `agreed`, `clearance_pending`,
  `signed`, plus `withdrawn`, `failed`, `blocked`) and one validator pipeline,
  each refusal carrying its own reason code;
- commit order money → contract → registration → history → market day, in one
  transaction, so a failed clearance or an injected fault leaves every balance
  as it was;
- registration written by this engine with `kind` and `state`; a signed player
  the buyer cannot register reads `ineligible` and the deal stays `signed`;
- god's force, block and rewrite all commit through the engine, and force never
  bypasses the window or the list;
- the player page shows the state a deal reached and the reason it failed;
- `market_sim deal` runs the path headless.

## Proof

### Isolated run

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- \
    deal --from ENG-ARS1 --to ENG-AVL1 --fee 5000000
proposed deal:01f6c74d-…:2026-08-15:1: ENG-ARS1 -> ENG-AVL1 for £5.0M on 2026-08-15
agreed: agreed ()
signed: signed; cash £106.4M; registration registered
market_sim deal: {"cash":106381755,"clears_on":"","fee":5000000,"from":"ENG-ARS1",
"headroom":55240390,"ok":true,"registration":"registered","rolled_back":false,
"state":"signed","to":"ENG-AVL1","window_id":"2026-27-summer"}
```

The same verb on the paths that must not move money:

```text
$ … -- deal --from ESP-ALA1 --to ENG-ARS1 --fee 500000 --inject clearance
agreed: agreed ()
signed: failed; cash £119.2M; registration none
market_sim deal: {"clears_on":"2026-08-19","ok":false,"reason":"no_clearance",
"registration":"none","state":"failed",…}

$ … -- deal --from ENG-ARS1 --to ENG-AVL1 --fee 5000000 --inject fault
agreed: agreed ()
signed: agreed; cash £111.4M; registration none
market_sim deal: {"ok":false,"reason":"injected","rolled_back":true,
"state":"agreed",…}

$ … -- deal --from ENG-ARS1 --to ENG-AVL1 --fee 5000000 --inject registration
agreed: agreed ()
signed: signed; cash £106.4M; registration ineligible
market_sim deal: {"ok":true,"registration":"ineligible","state":"signed",…}
```

### Screenshots

The player page's TRANSFER block after a £24m move from Arsenal to Aston Villa
on desktop. Reproduce with `tools/deal_shots.gd`.

![the transfer block on desktop](images/market-20261128-deals-1600.png)

The same block in the handset pose: the same five lines, folded into two
columns with no clipping.

![the transfer block on a phone](images/market-20261128-deals-phone-1826.png)

### Suites

`gd-tools test tests/test_market_deals.gd` — 19 tests: the happy path (contract,
registration, both balances, the market day), one test per validator with its own
reason code (`window_closed`, `not_at_club`, `live_deal`, `terms_incomplete`,
`refused_consent`, `no_cash`, `ffp`, `list_refused`), the failed clearance that
moves nothing, the refused registration that signs and marks `ineligible`, the
injected fault that rolls back money, contract and market day together, the
mid-season move that keeps the old club's stat line and re-homes the injury, the
shirt number kept when free and replaced when taken, the veto that survives the
window, the page block that shows the state and the reason, and the verb's four
paths.

```text
[OK] All 19 test(s) passed.
```

All 793 tier-1 impacted tests pass. Patch coverage on one suite is 81%; the
full impacted run is higher.

## Notes

- **What L5 lands:** the `deal`, `deal_event` and `player_registration` tables,
  `MarketDeals` (the state machine and the commit), `MarketDealRules` (the
  validator pipeline), `MarketDealRecords` (the rows), the player page's TRANSFER
  block, `market_sim deal` and `tools/deal_shots.gd`.
- **What is a stub until its level:** the list, homegrown and permit checks
  always pass and are filled by [#448](https://github.com/waigore/footballsim/issues/448);
  clearance is an instant pass with a deterministic due date until
  [#447](https://github.com/waigore/footballsim/issues/447); the FFP check is a
  pass until [#449](https://github.com/waigore/footballsim/issues/449). The deal
  engine never moves money before `signed`.
- **Registration is written, not owned:** this level writes the row the list
  rules will read, so a later level extends it without touching the engine.
- The veto is a `blocked` deal read by player, buyer and window; it is not a
  separate table, and a new window starts clean.
- No new rule was needed: the states, the commit order and the validator list
  are [Transfers](transfers) and [DR-20261128-23](dr-20261128-23); god's matrix
  is [DR-20261128-28](dr-20261128-28).
