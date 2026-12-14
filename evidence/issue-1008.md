# Evidence — issue #1008

- Issue: https://github.com/waigore/footballsim/issues/1008
- PRs: https://github.com/waigore/footballsim/pull/1662 (merged)
- Platform(s) exercised: wiki + constraint checker / Alloy (desktop CI)

## Expected

- Stale "resets to 1.0" / "fresh at full stamina" lines gone.
- Who-off, who-on and tired-legs timing fully documented.
- Formal predicates for entry, who-off and trigger floors landed.
- Design Record and Design Changelog updated.

## Proof

### Wiki

- [DR-20261214-02](../dr-20261214-02)
- [Substitutions](../substitutions) — who-off need formula; timing floors and roll
- [Match — Stamina](../match#stamina) — dugout reads need + condition-adjusted overall (no quality-blind score)
- [Match AI](../match-ai) — who-off / who-on / floors named
- [Substitutions constraints](../Substitutions-constraints) — `C-SUB-10…12`

### Logs

```text
python tools/constraints/check.py --domain substitutions --check
# 12 predicates, 12 with tiers
python tools/constraints/check.py --domain substitutions --plants
# 24 plants, 1 control, 14 alloy maps
```

## Notes

Issue #919 already shipped the unified who-on law (`C-SUB-08`) and removed the Injuries "fresh at full stamina" line. This issue finishes the documentation and proves entry, who-off and the tired-legs floors.
