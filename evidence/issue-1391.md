# Evidence — issue #1391 (formal family: Alloy tools under tools/formal/)

- Issue: https://github.com/waigore/footballsim/issues/1391
- PR: https://github.com/waigore/footballsim/pull/1399 (commit `3b240d59`)
- Platform(s) exercised: macOS desktop + Linux CI (tier 2)

## Expected

`tools/formal/` owns Alloy tooling as well as models: `alloy_check.py` (moved
from `tools/constraints/check_alloy.py`) and `setup_alloy.sh` (moved from the
`tools/` root). Tier 2 and docs use the new paths only; the retired paths are
absent. Per-domain `.als` layouts are untouched.

## Proof

### Logs

```text
$ ls tools/formal/alloy_check.py tools/formal/setup_alloy.sh
tools/formal/alloy_check.py
tools/formal/setup_alloy.sh

$ find tools/formal -name '*.als' | wc -l
191

$ find tools/formal -name model.als | wc -l
21

$ ls tools/constraints/check_alloy.py tools/setup_alloy.sh
ls: tools/constraints/check_alloy.py: No such file or directory
ls: tools/setup_alloy.sh: No such file or directory
```

Tier 2's Alloy step invokes the moved checker:

```text
tier2.yml:479  python tools/formal/alloy_check.py --jar "$RUNNER_TEMP/alloy.jar" ...
```

## Notes

The move keeps names and meaning; only the location changes. The models stay
per domain under `tools/formal/<domain>/`, and the 20-domain Alloy matrix (19 domains + development) remains in
tier 2, so the PR-check budget is unaffected.
