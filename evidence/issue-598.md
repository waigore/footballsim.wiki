# Evidence — issue #598

- Issue: https://github.com/waigore/footballsim/issues/598 (#574 container)
- PR: #628 (merged)
- Platform(s) exercised: Linux headless (Godot 4.7.2, gd-tools, `market_sim` CLI)

## Expected

- An over-budget agree and seal each fail with `deal.reason = "wage_budget"`,
  and `club_finance.cash` and the `club_ledger` count are unchanged.
- Force skips the check, signs, and the deal carries `god = force` plus one
  `deal_event` row with reason `wage_budget_override`; a second seal adds none.
- A deal at exactly `wage_budget` is accepted; one pound above is refused.
- A non-converted loan is not gated. Obligations skip the gate with no override
  row. Renewals and option exercises hit the same ceiling.
- `market_sim deal --wage` prints the projected bill, the budget and the gap, and
  exits 1 when over budget without force.
- The AI proposes no wage that would breach the ceiling.

## Proof

### Isolated walk

```text
$ tools/market_sim.sh deal --wage
{"ok": true, "refused": "wage_budget", "forced": "signed", "override": true}
```

The walk refuses the over-budget agree with `wage_budget`, then force signs it
and stamps exactly one `wage_budget_override` event.

### Suite

```text
$ gd-tools test tests/test_market_deals.gd
[OK] All 27 test(s) passed.
```

`tests/test_market_deals.gd` covers the refuse at agree and seal (with cash and
ledger count unchanged), the forced signing and its single stamp, the
replacement player not double-counting his own wage (exactly at budget accepted,
one pound above refused), the loan exemption, the obligation skip with no event,
renewals and option years against the same ceiling, and the AI cap.

## Notes

- Wiki: [Finances](finances), [Transfers](transfers), [Market AI](market-ai);
  record [DR-20261129-06](dr-20261129-06).
- Code: `market_deal_rules.gd`, `market_deal_commit.gd`, `market_ai.gd`,
  `market_completeness.gd`, `market_contract_review.gd`, `market_deal_copy.gd`,
  `tools/market_sim/deal.gd`.
