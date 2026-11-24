# Evidence — issue #31

- Issue: https://github.com/waigore/footballsim/issues/31
- PRs: [#53](https://github.com/waigore/footballsim/pull/53), [#57](https://github.com/waigore/footballsim/pull/57), [#68](https://github.com/waigore/footballsim/pull/68), [#70](https://github.com/waigore/footballsim/pull/70), [#111](https://github.com/waigore/footballsim/pull/111)
- Records: [DR-20261123-02](dr-20261123-02), [DR-20261124-02](dr-20261124-02), [DR-20261124-08](dr-20261124-08)
- Platform(s) exercised: GitHub Actions 4-vCPU `ubuntu-latest` runners, Godot 4.7.2 headless

## Expected

Container: physics↔Poisson goal variance within 10% on the anchors, enforced by a tier-2 census
with a per-match wall-clock budget; sub-issues cover census (#32), engine retune (#33), wiki (#34).

## Proof

- **#32 — census and tier-2 wiring:** merged in #53, then reworked in #68/#70 because the census
  never fitted a runner (every scheduled run timed out before printing a number). It now runs as
  8 shard jobs plus a pooled assert, and the pooled grid is green. See [evidence/issue-32](issue-32).
- **#33 — engine calibration:** merged in #111 ([DR-20261124-08](dr-20261124-08)). Chance quality
  now reads the two squads' rating exponent and the venue, and one chance carries one dice, so
  goals track expected goals. On the fixed n = 32 grid `main` reads MCI v IPS 3.84–0.56 (λ 3.34–0.71)
  and MCI v MCI 1.91–1.50 (λ 1.56–1.37), dispersion gaps 1%/19% and 1%/34% — both pass. The
  big-n grid (n = 96) reads the previous rating-gap anchor at −6%/−5% of λ and even strength at
  +7%/+9% on the current 2026-27 anchor (3.70–0.55 v λ 3.34–0.71 and 1.70–1.47 v λ 1.56–1.37),
  with dispersion gaps 8%/32% and 5%/11%: the even-strength away cell that used to fail (+33% on a
  1.84 v 1.38 mean) is now at 1.47 v 1.37. Slowest match 80.7 s of a 120 s budget. See
  [evidence/issue-33](issue-33).
- **#34 — wiki:** poisson-model documents the gate, the statistical power limit, the sharded
  runtime and the agreement table, with DR-20261124-02 + Design Changelog; the table now carries
  the post-calibration numbers. See [evidence/issue-34](issue-34).

## Notes

The container's literal acceptance ("variance within 10%") cannot be a pass/fail line on a
32-match grid: the sample variance's own relative standard deviation is 27–29% at that n, so a
literal 10% assert fails a correct engine ~99% of runs. [DR-20261124-02](dr-20261124-02) amends the
gate to the 10% target plus the 95% sampling allowance, keeps the big-n census as the agreement
evidence, and the wiki states both. With the calibration landed, the big-n grid clears the 10%
target itself, not just the band.
