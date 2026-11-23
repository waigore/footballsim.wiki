# Evidence — issue #34

- Issue: https://github.com/waigore/footballsim/issues/34
- PRs: docs-only (wiki pushes; repo docs ship in PR #53)
- Platform(s) exercised: wiki

## Expected

Wiki documents the variance + timer gate and tier-2 ownership; the poisson-model open-item
wording updated; Design Changelog entry for the calibration-contract change.

## Proof

- [poisson-model](poisson-model): new "Agreement with the engine (gated, variance
  calibration open)" section — metric, anchors, grid (n = 32, seeds 7000 + 13·i), 60 s
  per-match budget, tier-2 ownership, means-not-gated note, refreshed n = 40 table with the
  honest current numbers, and the decomposition of the remaining variance gaps.
- [DR-20261123-02](dr-20261123-02): accepted record for the gate (incl. the owner's budget
  decision) + [design-changelog](design-changelog) entry + design-records index row.
- Repo `docs/testing.md`: tier-2 shard budget 45 min + a Poisson-agreement census section.

## Notes

The open-item closure ("drop the open tag with evidence after a green census") is
deliberately NOT done — the variance gate is red until #33's calibration lands. The section
keeps the open-item framing with the live gate state.
