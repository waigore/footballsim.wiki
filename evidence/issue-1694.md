# Evidence — issue #1694

- Issue: https://github.com/waigore/footballsim/issues/1694
- Sub-issues: [#1695](https://github.com/waigore/footballsim/issues/1695) (match engine), [#1696](https://github.com/waigore/footballsim/issues/1696) (formal verification)
- PR: https://github.com/waigore/footballsim/pull/1711 (merged, 8e30118)
- Platform(s) exercised: headless desktop sim; the match core is shared with mobile.

## Expected

On a save or block, the ball leaves from within the body's stretch of the
pre-contact stance. Unreachable goal-plane crossings and shot lanes make no
contact. Mean goals track mean displayed xG. Block frequency does not collapse.
Wiki rules describe the keeper stretch, outfield stretch, contact snap and
rebound normal.

## Proof

### Engine and formal checks

```text
$ gd-tools test tests/test_match_contact_constraints.gd
13 passed

$ gd-tools test <17 impacted suites>
730 passed
```

```text
$ python tools/constraints/check.py --domain match-contact --check --plants --print-summary
5 predicates, 5 with tiers, 0 deferred, 6 plants, 1 controls, 0 alloy maps

$ python tools/constraints/check.py --all --check
30 registries, 319 facts, 0 pending

$ python tools/constraints/run_constraints_lint.py
All 30 domains and the cross-domain pass passed.
```

### Reduced census (n=4 per anchor)

The reduced sample pools 16 team matches. The slowest match was measured while
two census processes shared the machine, so the full tier-2 budget is checked on
`main`, not here.

```text
CENSUS mci_ips n=4  goals 5.00-0.25  xG 4.19-0.47  gap 19%/46% (band 22%/119%)
CENSUS mci_mci n=4  goals 2.50-1.50  xG 1.79-0.80  gap 40%/87% (band 102%/240%)
CENSUS-POOLED n=16  goals 2.31  xG 1.81  gap 27.6% (band 43.8%)
```

### Full-match sample

```text
SEED 7000 goals 4-0  shots 37-8  ot 6-0  saves 0-2  blocks 0  xg 3.70-0.72
SEED 7013 goals 2-1  shots 23-8  ot 5-1  saves 0-2  blocks 3  xg 2.08-0.79
```

Saves and blocks still occur; the dominant side's keeper is rarely tested.

### Wiki

- `open-play`: keeper stretch, outfield stretch, contact snap, rebound normal,
  claim radii and the retired `+3.2 m` pad.
- `match-contact-constraints`: registry mirror for `C-CONTACT-01..05`.

## Notes

`C-CONTACT-01..05` are proved by the runtime oracle (tier A) and the seeded
property fuzz (tier B) in `tests/test_match_contact_constraints.gd`. There is no
tier C model: the facts are real-valued distances and speed-scaled reflections,
which the relational Alloy domains do not carry.
