# Evidence — issue #1676

- Issue: https://github.com/waigore/footballsim/issues/1676 (part of #1533, container #1529)
- PRs: slice 1 https://github.com/waigore/footballsim/pull/1807 (merged); slice 2 batches https://github.com/waigore/footballsim/pull/1811 and https://github.com/waigore/footballsim/pull/1813 (merged)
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

The remaining 31 consumers mostly need squad data, so they cannot move until the
two full doors free headroom or suites fold; the `teams` pin stays until then.

## Notes

- Slice 1 is a pure decomposition: no rule, seed, save-dir or pristine snapshot
  changed.
- The full formation rename in one PR measured 61 impacted suites (over the
  38/PR cap), so the production call-site migration is split into follow-up
  batches; each batch stays under the cap.
- #1676 stays open until slice 2 lands and the `teams` pin is deleted.
