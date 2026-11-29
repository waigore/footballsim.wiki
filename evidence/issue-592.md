# Evidence — issue #592

- Issue: https://github.com/waigore/footballsim/issues/592
- PRs: https://github.com/waigore/footballsim/pull/647 (merged)
- Platform(s) exercised: macOS arm64, OpenJDK 21, Alloy 6.2.0

## Expected

An Alloy model of deal states, validator order, money conservation, the
amortisation schedule, disposal and the god force matrix, checked on tier 2
against the registry, with broken variants that prove the model finds the
defects the theme exists to catch. Missing IDs or asserts without IDs fail the
drift gate. The jar and its checksum are pinned. No Alloy runs in gameplay or on
the PR merge gate.

## Proof

```text
$ python tools/check_alloy.py --jar alloy.jar \
    --model tools/formal/market/model.als \
    --broken signed_after_commit=tools/formal/market/broken/signed_after_commit.als \
    --broken one_shot_amort=tools/formal/market/broken/one_shot_amort.als \
    --broken bonus_uncounted=tools/formal/market/broken/bonus_uncounted.als
alloy: model.als clean and satisfiable; 3 broken variant(s) caught

$ python tools/check_market_constraints.py --check --print-summary \
    --alloy tools/formal/market/model.als
31 predicates, 26 with tiers, 5 deferred

$ python tools/check_market_constraints.py --self-test
self-test: 10 bad shapes caught, a clean registry and oracle passed
```

Deleting the C-LOAN-02 assert from a copy of the model exits 1 with
`FAIL C-LOAN-02: tier C but the model does not declare it`. Adding
`C-NOT-REAL` exits 1 with `FAIL C-NOT-REAL: the model declares an ID the
registry does not hold`.

The pinned jar is Alloy `6.2.0.202501090817`, SHA-256
`6b8c1cb5bc93bedfc7c61435c4e1ab6e688a242dc702a394628d9a9801edb78d`.

## Notes

- Model, broken variants and mapping: `tools/formal/market/`.
- Scope: `4 Deal, 3 Club, 3 Player, 4 Season, 6 Row, 8 Slice, 4 Event,
  3 Registration, 2 Rollback, 3 ForceStamp, 8 Int`; a `sanity` run proves the
  facts are satisfiable.
- The tier-2 `alloy` job is in `sticky.needs`; a failure writes
  `.gd-tools/alloy-ci.json` with the failing assert for the sticky body.
- No PR-gate Alloy step was added; the registry lint stays the tier-1 check.
