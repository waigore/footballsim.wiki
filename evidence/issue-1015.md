# Evidence — #1015 Managerial job market (container)

Parent: [#1015](https://github.com/waigore/footballsim/issues/1015). Sub-issues:
[#1019](https://github.com/waigore/footballsim/issues/1019) wiki,
[#1021](https://github.com/waigore/footballsim/issues/1021) sim,
[#1023](https://github.com/waigore/footballsim/issues/1023) save/tick,
[#1024](https://github.com/waigore/footballsim/issues/1024) hub UI,
[#1025](https://github.com/waigore/footballsim/issues/1025) encyclopedia,
[#1026](https://github.com/waigore/footballsim/issues/1026) formal verification.

## Expected outcome

Over a season, seats empty and fill; caretakers and retirements happen; the Jobs
hub and encyclopedia show it; career stats follow each manager across clubs;
seed 1000 season one stays bit-identical; the `jobs` registry proves its
predicates.

## Proof

| Check | Result |
|-------|--------|
| Season 1 seed 1000 digest vs `main` | identical SHA-256 `7ecdef9…a9899` on both trees (380 fixtures + table) |
| `test_jobs.gd` | 11 passed — bootstrap seats every club, sack opens a vacancy, appoint closes it, block/unblock, poach compensation, accrual once, forfeits vs double void, retirement, daily tick, hub/episode views, clean oracle |
| `test_jobs_ui.gd` | 13 passed — hub + inspector layout at 1600 and 913, doors, rail, manager page follows the person, retired/unemployed pages, club seat/vacancy chip, snapshot fallback |
| `test_jobs_constraints.gd` | 8 passed — registry, corpus + control, clean scan, each plant, unknown scope |
| Tier-1 impacted suites | 1458 passed, 0 failed |
| `check_jobs_constraints.py --check --plants` | 9 predicates, 9 with tiers, 0 deferred, 4 plants, 1 control |
| `check_constraints_all.py --check` | 18 registries, 201 facts, 0 pending |
| arch / ui / data-ids / no-comments / docs / tools-hygiene | OK |
| e2e smoke + all-leagues smoke | OK (1-2 seed 1000; 11 leagues to 24 days) |

## Screenshots

![Jobs hub](images/issue-1015-league-jobs-1600.png)

Desktop 1600×900 (`league-jobs`): the `JOBS` hub with a sacked club's vacancy and
shortlist, the sack rumour, the contracts band and the unemployed pool with
reputation lines.

## Platforms

Desktop (1600×900). The hub reuses the shared sheet board, so the phone board
(913×411) is covered by `test_jobs_ui.gd` layout assertions.

## Notes

- Pre-existing market `C-REG-01` breach at rollover is unchanged by this work
  (present on `main`).
- Tier C Alloy is a model-ahead gap; the oracle and fuzz tiers land now.
