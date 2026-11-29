# Evidence — issue #587

- Issue: https://github.com/waigore/footballsim/issues/587
- PRs: #621 (merged)
- Platform(s) exercised: Linux headless (Python 3.11; Godot 4.7.2 CI runner)

## Expected

- `data/market_constraints.json` holds 31 predicates, 24 with tiers and 7
  deferred (`C-WAGE-01/02/03` → #598, `C-PRIZE-01/02` → #597,
  `C-ARREARS-01/02` → #599).
- `python tools/check_market_constraints.py --check --print-summary` prints
  `31 predicates, 24 with tiers, 7 deferred` and exits 0.
- `--check` exits 1 and names the ID for a page drop, a registry drop, a
  duplicate, an empty-tiers entry with no deferral, and a tier `D`.
- `--alloy tools/formal/market/model.als` exits 0 with `no model` before L5; a
  stub model declaring `C-NOT-REAL` exits 1 naming that ID.
- The Market constraints wiki page lists all 31 IDs verbatim with the
  tier-ownership column.
- The Design Record is published, indexed and in the Changelog.

## Proof

### Registry summary

```text
$ python3 tools/check_market_constraints.py --check --print-summary
31 predicates, 24 with tiers, 7 deferred
exit 0
```

### The checker catches its samples

```text
$ python3 tools/check_market_constraints.py --self-test
self-test: 5 bad shapes caught, a clean registry passed
exit 0
```

### A ghost ID on the prose page fails

```text
$ python3 tools/check_market_constraints.py --check --page /tmp/page-with-ghost.md
FAIL C-GHOST-99: on the prose page but not in the registry
exit 1
```

### The Alloy stub names its unknown ID

```text
$ python3 tools/check_market_constraints.py --check --alloy /tmp/stub.als
FAIL C-NOT-REAL: the model declares an ID the registry does not hold
exit 1
```

### No model yet

```text
$ python3 tools/check_market_constraints.py --check --alloy tools/formal/market/model.als
31 predicates, 24 with tiers, 7 deferred
no model
exit 0
```

## Notes

- The wiki page Market constraints mirrors `data/market_constraints.md`; the
  tier-1 `market-constraints-lint` job compares the registry to the repo mirror,
  and the wiki page is kept in step by the same change.
- Design Record [DR-20261129-04](dr-20261129-04).

## Revision — wiki ↔ registry sync restored

A later edit to the wiki (a wage-gate design draft for #598, code not yet
merged) moved `C-WAGE-01/02` to tier `A` and `C-WAGE-03` to `deferred #593`
while the registry still defers all three to #598. The three rows are back to
`deferred #598`; the registry, the repo mirror and the wiki page now agree
row for row (31 IDs, 24 with tiers, 7 deferred). When #598 or #593 merges, its
PR must move the registry and the wiki page together.

```text
$ python3 tools/check_market_constraints.py --check --print-summary
31 predicates, 24 with tiers, 7 deferred
exit 0

wiki ids 31   mirror ids 31   registry ids 31
mismatches: none
```

## Status

Merged in #621 on 2026-11-29 (squash, `a6d34dc`). Tier-1 checks green:
`market-constraints-lint`, `tests` (31 suites, 4m10s), `e2e-smoke`, and every lint.
Wiki↔registry parity restored on the same day; ready for verification.
