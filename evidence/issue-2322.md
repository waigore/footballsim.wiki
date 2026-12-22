# Evidence — issue #2322

- Issue: https://github.com/waigore/footballsim/issues/2322
- PRs: https://github.com/waigore/footballsim/pull/2325 (merged)
- Platform(s) exercised: Linux headless Python tooling; no Godot UI change

## Expected
Land the tier-2 measured cold-open query ceiling candidate over `tools/arch/query_ceilings.json` and cite DR-20261209-03.

## What changed
- Recorded the new `league:place` surface at `4`.
- Lowered `league:rules` `181 -> 118` and `league:setup` `147 -> 127`.
- The store stays sorted by surface id.

## Proof
### Logs
Store check and guard:

```text
sorted ok 47
league:place 4
league:rules 118
league:setup 127
lint_query_ceilings self-test OK.
Query ceiling guard OK.
PR size: 1 files (max 64), 5 churn (max 2880), 0 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

## Notes
The PR cites DR-20261209-03 in its body. Implemented from the issue's bullet list; tier-1 checks all passed.

### Merged
- https://github.com/waigore/footballsim/pull/2325 (squash-merged 2026-12-22, `d4bd12f2`)
