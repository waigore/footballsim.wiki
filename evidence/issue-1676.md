# Evidence — issue #1676

- Issue: https://github.com/waigore/footballsim/issues/1676 (part of #1533, container #1529)
- PRs: slice 1 https://github.com/waigore/footballsim/pull/1807 (merged); slice 2 batches https://github.com/waigore/footballsim/pull/1811, https://github.com/waigore/footballsim/pull/1813, https://github.com/waigore/footballsim/pull/1871 and https://github.com/waigore/footballsim/pull/1873 (merged); final batch https://github.com/waigore/footballsim/pull/1883 (merged)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2, Python 3.11

## Expected

- Formation tables live on their own type; the club catalogue stays thin.
- `scripts/data/teams.gd` at most 15 direct suites, pin deleted, no new hub
  entries, every door-family file at most 15.
- Caps and the tier-1 wall hold.

## Proof

### Slice 1 — formation split (PR #1807)

`scripts/data/formations.gd` (`class_name Formations`) now owns:

- the twelve formation statics (`catalogue_ids`, `is_catalogue`, `shirts`,
  `jobs`, `slot_at`, `shirt_for`, `role_slot`, `slots`, `formation_slot`,
  `formation_slot_for`, `line_counts`, `map_label`);
- `FORMATIONS`, `FORMATION_LABELS`, `FALLBACK_SLOTS`, `DEFAULT_FORMATION`,
  `DEFENDER_JOBS`, `CANONICAL_ROLES` (the 12-role union incl. `CB`);
- dead members `FIXTURE`, `shirt_count`, `shirt_job`, `FORWARD_JOBS` removed.

`TeamData` keeps the catalogue proxies and thin forwarders for production call
sites; eight formation-only suites now name `Formations`.

Measured direct suites:

```text
scripts/data/teams.gd         44 -> 43   (pin stays until the catalogue half)
scripts/data/formations.gd    0 -> 8     (cap 15)
```

The teams pin stays because the catalogue half (35 catalogue-only suites) is
slice 2 of the same issue.

### Logs

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (773 .gd files, 8 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 929 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 10 files (max 64), 383 churn (max 2880), 17 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ gd-tools test --timeout 240 --parallel 4 <17 impacted suites>
631 passed, 0 failed  (342.49 s)
```

### Slice 2 batches so far

| PR | Suites repointed | Door | teams.gd after |
|----|------------------|------|----------------|
| #1811 | 5 `team_ids`-only | `PLRepositoryCatalogue.shared().club_ids()` (15, cap) | 38 |
| #1813 | 7 `get_team`-only | `PLRepositoryPlayers.shared().team()` (15, cap) | 31 |
| #1871 | 8 already in a door's cone | `PLRepository` / `Catalogue` / `Players` (no new consumer) | 23 |
| #1873 | leftovers: `other()` to `TestSquad`, 2 club-id-only suites | `PLRepository` | 22 |

#1871 is the no-headroom batch: each suite already reached the door it now
names, so the capped doors absorb them without growth. Six further suites were
tried against `PLRepositoryDoors`, but that class sits below the catalogue in
the inheritance chain and has no `club_ids` / `team`, so those edits were
reverted.

#1873 moves `TeamData.other()` (test-only) onto `TestSquad` and repoints
`test_fixture_calendar` / `test_reserve_teams`, which only wanted club ids.

The remaining 22 consumers mostly need squad data, so they cannot move until the
two full doors free headroom or suites fold; the `teams` pin stays until then.

### #1873 logs

```text
$ gd-tools test --timeout 240 --parallel 4 <16 impacted suites>
[OK] All 519 test(s) passed.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 6 files (max 64), 20 churn (max 2880), 16 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (789 .gd files, 8 hubs)
```

CI on the merged PR: tests 4m26s, e2e-smoke 3m54s, static-lints,
constraints-lint, build, ux-vlm and ai-bench-report all green.

Two trims were deferred: removing the dead `PLRepository.CANONICAL_ROLES` copy
and moving `REFEREE` to `MatchOfficial`. Both fan out to suites with
pre-existing failures (`test_wiki_season` 12 failed / 21 passed on `main` too)
or to 39 suites (over the 38/PR cap), so they need their own PRs.

### #1871 logs

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (789 .gd files, 8 hubs)

$ python3 tools/lint/lint_arch.py   (GITHUB_BASE_REF=origin/main)
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 8 files (max 64), 112 churn (max 2880), 8 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ gd-tools test --timeout 240 --parallel 4 <7 impacted suites>
[OK] All 122 test(s) passed.

CI on the merged PR: tests 2m34s, e2e-smoke 2m57s, static-lints,
constraints-lint, build, ux-vlm and ai-bench-report all green.
```

`test_spanish_pyramid` was dropped from this batch: its one failing calendar
assertion (922 vs 842 fixtures) reproduces on unmodified `main`, so it is a
pre-existing failure unrelated to the repoint.

### Slice 2 completed — teams hub retired (PR #1883)

[#1883](https://github.com/waigore/footballsim/pull/1883) merged as `7c912a7c`.
The remaining 22 consumers were cleared without a single capped door growing:

- `competitions`, `leagues` and `club_ids` moved down to
  `PLRepositoryDoors` (club/competition reads). `PLRepositoryCatalogue`
  inherits them and gets thinner, and the door has a wider club-list API.
- Two `PLRepositoryDoors` slots were freed by moving `test_german_relegation`
  and `test_market_move` onto the deeper door they already named
  (`PLRepositoryCatalogue.shared()` / `PLRepositoryPlayers.shared()`, which
  inherit the Doors methods). No door gained a consumer.
- Seven `TeamData` consumers switched to
  `PLRepositoryDoors.shared().club()` / `.club_ids()`: `test_belgium_cups`,
  `test_portugal_cups`, `test_jobs_ui`, `test_managers`, `test_tactics`,
  `test_marking_constraints` and `test_match_engine_fuzz`. The `club()` dict
  already carries `manager`, `formation`, `style` and `stadium`, which is all
  those suites read, so no assertion changed.

Measured direct suites:

```text
scripts/data/teams.gd                 22 -> 15   (pin deleted)
scripts/data/pl_repository_doors.gd   12 -> 15   (cap 15)
scripts/data/pl_repository_catalogue.gd 15 -> 15 (inherits the moved reads)
scripts/data/pl_repository_players.gd 15 -> 15
scripts/data/pl_repository.gd         15 -> 15
scripts/data/pl_repository_season.gd   6 -> 6
```

The hub allowlist drops from 8 to 7 entries. Formation tables live on
`Formations` from slice 1, and the catalogue door is thinner.

### #1883 logs

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (789 .gd files, 7 hubs)

$ python3 tools/lint/lint_arch.py --base-ref origin/main
only local failure: shots/ux_driver.gd (gitignored artifact, not in repo diff);
no other failures; CI static-lints green

$ python3 tools/lint/lint_no_comments.py
All 946 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 12 files (max 64), 152 churn (max 2880), 31 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ gd-tools test --timeout 240 --parallel 4 <31 impacted suites>
[OK] All 775 test(s) passed.  (51.02 s)

$ gd-tools test --timeout 240 --parallel 4 <13 key suites>
[OK] All 279 test(s) passed.  (26.64 s)
```

CI on the merged PR: tests 6m4s, e2e-smoke 2m46s, static-lints,
constraints-lint, build, ux-vlm and ai-bench-report all green.

## Notes

- Slice 1 is a pure decomposition: no rule, seed, save-dir or pristine snapshot
  changed.
- The full formation rename in one PR measured 61 impacted suites (over the
  38/PR cap), so the production call-site migration is split into follow-up
  batches; each batch stays under the cap.
- Slice 2 landed with #1883: `teams.gd` is at 15 direct suites, the pin is deleted, and every door-family file stays within 15.
