# Evidence — issue #1640

- Issue: https://github.com/waigore/footballsim/issues/1640
- PRs: #1645 (merged)
- Wiki: interest-constraints, season (§Auto advance), ux/league-season pushed
- Wiki: interest-constraints, season (§Auto advance), ux/league-season

## Expected

Wiki documents setup, AA visibility/persistence, the S1–S9 Continue matrix,
`STOP`, ToI News, per-club alerts and the stop catalog. Formal interest
domain registers C-INT-04..08 with matching prose, Oracle and fuzz checks.

## Proof

```text
python tools/constraints/check.py --domain interest --check   exit 0 (8 predicates)
python tools/constraints/check.py --domain interest --plants  exit 0 (5 new plants + control)
python tools/constraints/run_constraints_lint.py              all 28 domains pass
```
