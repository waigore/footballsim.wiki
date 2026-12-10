# Evidence — issue #1457

- Issue: https://github.com/waigore/footballsim/issues/1457
- Parent: #1453 Data doors and query ceilings
- PRs: #1526 (sweep + meter + guard), #1528 (shell/match/overlay meters), #1544 (search overlay meter), #1545 (league:rules ratchet) — all merged
- Design Record: [DR-20261209-03](dr-20261209-03)
- Platform(s) exercised: Linux desktop 1600×900 (headless sweep and live catalogue)

## Expected

Every product UI surface is measured cold (caches reset first), has an absolute
query ceiling in `tools/arch/query_ceilings.json`, fails tier 2 on growth or a
skipped recorded surface, and ratchets down (or records a new surface) through a
`todo` issue. `0` stays `0`; otherwise the target is `measured + 2`. A ceiling
rise needs a cited Design Record.

## Proof

### Screenshots

The UI-host meter PR touches presentation entry points only, so the catalogue
poses are unchanged. These are the live captures the ux-vlm gate graded.

| Screen | Evidence |
|--------|----------|
| main-menu | [PNG](images/ux-20261210-main-menu-1600.png) |
| settings | [PNG](images/ux-20261210-settings-1600.png) |
| quit-confirm | [PNG](images/ux-20261210-quit-confirm-1600.png) |
| fixture-picker | [PNG](images/ux-20261210-fixture-picker-1600.png) |
| pre-match | [PNG](images/ux-20261210-pre-match-1600.png) |
| match-hud | [PNG](images/ux-20261210-match-hud-1600.png) |
| match-hud-hidden | [PNG](images/ux-20261210-match-hud-hidden-1600.png) |
| league-hub | [PNG](images/ux-20261210-league-hub-1600.png) |
| league-interest | [PNG](images/ux-20261210-league-interest-1600.png) |
| encyclopedia | [PNG](images/ux-20261210-encyclopedia-1600.png) |

### Logs

The headless sweep covers all 42 surfaces. Two repeat runs on the same tree
produced identical counts.

```text
SWEEP OK surfaces=42 wall=6.1s out=.gd-tools/query_ceilings_measured.json
Query ceiling sweep OK (42 surfaces).

league:bracket 579   league:cup 579   league:europe_stage 3278
wiki:cup 528         wiki:league 252  wiki:team 170
match:hud 0          shell:menu 0     overlay:search 7
```

The guard self-test proves first sighting (`0 -> 0`, `N -> N+2`), regression
failure, downward ratchet, raise rejection, DR-justified raise and the
missing-surface failure:

```text
$ python tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.

$ python tools/lint/lint_query_ceilings.py --measured .gd-tools/query_ceilings_measured.json
Query ceiling sweep OK (42 surfaces).
```

Unit suite:

```text
$ gd-tools test tests/test_query_ceilings.gd
8 passed, 0 failed
```

## Notes

- The sweep resets `PLRepository`, `EntityLabel` and `EntitySearch` before each
  surface, so counts are cold-open and independent of traversal order.
- `overlay:search` is metered at `EntitySearch.run()`, so both search hosts are
  covered without manual surface registration.
- Profile harness scripts are never mounted by the sweep, so they stay out of
  the surface set.
- Tier 2 runs the sweep, uploads the measured/candidate JSON and opens a
  `todo` ratchet issue when a surface is new or cheaper.
