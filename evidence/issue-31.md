# Evidence — issue #31

- Issue: https://github.com/waigore/footballsim/issues/31
- PRs: [#53](https://github.com/waigore/footballsim/pull/53), [#57](https://github.com/waigore/footballsim/pull/57), [#68](https://github.com/waigore/footballsim/pull/68), [#70](https://github.com/waigore/footballsim/pull/70)
- Records: [DR-20261123-02](dr-20261123-02), [DR-20261124-02](dr-20261124-02)
- Platform(s) exercised: GitHub Actions 4-vCPU `ubuntu-latest` runners, Godot 4.7.2 headless

## Expected

Container: physics↔Poisson goal variance within 10% on the anchors, enforced by a tier-2 census
with a per-match wall-clock budget; sub-issues cover census (#32), engine retune (#33), wiki (#34).

## Proof

- **#32 — census and tier-2 wiring:** merged in #53, then reworked in #68/#70 because the census
  never fitted a runner (every scheduled run timed out before printing a number). It now runs as
  8 shard jobs plus a pooled assert. See [evidence/issue-32](evidence/issue-32).
- **#33 — engine:** the gate itself is green on the pooled n = 32 grid (slowest match 80.1 s,
  budget 120 s), and a dispatched n = 96 census quantifies what remains: the engine's dispersion is
  near Poisson (var/mean 0.75–1.08) but even strength produces ~30% too many goals, so the failing
  cell is a level error, not a shape error. The retune is level-and-gradient work and is still
  open. See [evidence/issue-33](evidence/issue-33).
- **#34 — wiki:** poisson-model now documents the gate, the statistical power limit, the sharded
  runtime and the measured table, with DR-20261124-02 + Design Changelog. See
  [evidence/issue-34](evidence/issue-34).

## Notes

The container's literal acceptance ("variance within 10%") cannot be a pass/fail line on a
32-match grid: the sample variance's own relative standard deviation is 27–29% at that n, so a
literal 10% assert fails a correct engine ~99% of runs. [DR-20261124-02](dr-20261124-02) amends the
gate to the 10% target plus the 95% sampling allowance, keeps the big-n census as the agreement
evidence, and the wiki states both. Container stays open until the #33 level calibration lands.
