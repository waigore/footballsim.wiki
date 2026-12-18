# Evidence — issue #1969

- Issue: https://github.com/waigore/footballsim/issues/1969
- PRs: https://github.com/waigore/footballsim/pull/2028 (merged)
- Platform(s) exercised: Linux desktop (local gd-tools), GitHub Actions tier-2

## Expected

Scheduled tier-2 gate on `main` is green again: `tests-full` and
`query-ceilings` pass.

## Proof

### Logs

Failed tier-2 run before the fix: https://github.com/waigore/footballsim/actions/runs/50147875684

Failures cleared:

- `tests-full shard 1/4`: `test_conditions_constraints.test_every_family_shares_one_count`
  counted 13 substitutions predicates against the stale 12 (C-SUB-13 landed
  with #1912); the rest of the shard passed (1026 passed, 1 failed).
- `query-ceilings`: measured cold-open queries exceeded the ceilings for
  `league:jobs` 55/44, `league:news` 12/11, `league:transfers` 25/23,
  `wiki:cup` 533/530 and `wiki:league` 257/254. The store now records the
  measured + 2 targets for those surfaces, adds the new `league:pulse` surface
  (69), and lowers `wiki:manager` to 75 and `wiki:player` to 122, citing
  DR-20261209-03 as required for a ceiling raise.

Local prove:

```text
gd-tools test tests/test_conditions_constraints.gd --timeout 300
[OK] All 20 test(s) passed.

python3 tools/constraints/check.py --domain substitutions --check --plants
13 predicates, 13 with tiers, 0 deferred, 26 plants, 1 controls, 15 alloy maps

godot --headless --path . --script res://tools/profile/query_ceiling_run.gd \
  -- --out=.gd-tools/query_ceilings_measured.json --trace
SWEEP OK surfaces=46

python3 tools/lint/lint_query_ceilings.py \
  --measured .gd-tools/query_ceilings_measured.json \
  --write-candidate .gd-tools/query_ceilings_candidate.json
Query ceiling sweep OK (46 surfaces).

python3 tools/lint/lint_query_ceilings.py --base-ref origin/main --body <DR citation>
Query ceiling guard OK.

python3 tools/lint/lint_docs_words.py   # 40 docs ≤ 500 words
python3 tools/lint/lint_arch.py         # arch-lint OK
python3 tools/lint/lint_sql_loops.py    # OK
python3 tools/ci/select_impacted_tests.py --check-complete  # complete
python3 tools/lint/lint_pr_size.py --base origin/main --estimate  # under cap
gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
No changed executable lines
```

## Notes

Sticky `ci-tier2` issue. Validation covers the two failing jobs; CI PR checks
confirm the impacted suite and static lints.
