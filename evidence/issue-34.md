# Evidence — issue #34

- Issue: https://github.com/waigore/footballsim/issues/34
- PRs: wiki pushes (pages below); repo docs in [#57](https://github.com/waigore/footballsim/pull/57), [#68](https://github.com/waigore/footballsim/pull/68), [#70](https://github.com/waigore/footballsim/pull/70)
- Platform(s) exercised: wiki + `docs/testing.md`

## Expected

The wiki states the dispersion and timer gate, the anchors, the budget and tier-2 ownership; the
poisson-model agreement item is closed with evidence; the Design Changelog records the
calibration-contract change.

## Proof

- [poisson-model](poisson-model) — "Agreement with the engine (gated)" replaces the open-item
  section: the band (`10% target + 95% sampling allowance`), why a literal 10% assert cannot pass
  a correct engine at n = 32, the four-way sharded grid with a pooled assert, the 120 s per-match
  budget measured on the runners, tier-2 ownership, means-not-gated, and the pooled n = 32 table
  with the big-n census beside it. The "open item" framing is gone.
- [DR-20261124-02](dr-20261124-02) — accepted record amending the gate (band, sharding, 120 s),
  with [design-changelog](design-changelog) entry and [design-records](design-records) index row.
  [DR-20261123-02](dr-20261123-02) now points at the amendment.
- Repo `docs/testing.md` — census section rewritten for the sharded workflow, the sampling
  allowance and the 120 s budget, plus the local three-command census recipe.

## Notes

The acceptance item "open-item wording updated or closed after a green census" is satisfied by the
green pooled n = 32 run in [evidence/issue-33](evidence/issue-33): both anchors are inside the
band, so the page states a measured result instead of an open question.
