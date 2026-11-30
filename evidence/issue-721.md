# Evidence — issue #721

- Issue: https://github.com/waigore/footballsim/issues/721
- PRs: https://github.com/waigore/footballsim/pull/777 (merged); wiki DR-20261130-05
- Platform(s) exercised: headless Godot 4.7.2 suites + Python constraint checkers (desktop and mobile share the same sim modules)

## Expected

A ban that the player's club can no longer serve re-scopes once to the same kind
of football at his current club, keeping its match count, or lapses at the season
boundary when there is nowhere to serve it. Screens never print a ban the pitch
does not enforce.

## Proof

### Screenshots

Desktop 1600x900, generated season (seed 721). A two-match Premier League red ban is booked on a Leeds United starter; both surfaces name the serving competition.

**Encyclopedia — club squad STATUS column:** `BAN · PREMIER LEAGUE · BACK 29/AUG/2026`

![club squad STATUS](images/issue721-encyclopedia-status.png)

**Pre-match OUT:** `BAN  L. PERRI` → `PREMIER LEAGUE · 2 MATCHES`

![pre-match OUT](images/issue721-prematch-out.png)

### Suites

```text
gd-tools test tests/test_availability_constraints.gd
  → 28 passed (11 predicates; re-scope, cross-association, UEFA lapse, print/pitch)
gd-tools test tests/test_season_availability.gd tests/test_wiki_season.gd \
  tests/test_pre_match.gd tests/test_ui_pre_match.gd tests/test_market_contracts.gd
  → 104 passed
gd-tools test tests/test_availability_fuzz.gd tests/test_rollover_constraints.gd \
  tests/test_impact_map.gd
  → 20 passed (seeded move re-scopes without losing a match; ban_scope trace step)
gd-tools test --timeout 900 tests/test_season_rollover.gd
  → 29 passed (an unserved ban still carries; new ban_scope step in the trace)
```

### Constraint registry and formal tiers

```text
python3 tools/check_availability_constraints.py --self-test        → caught the bad shapes
python3 tools/check_availability_constraints.py --check            → 11 predicates, 0 deferred
python3 tools/check_availability_constraints.py --plants           → 12 plants, 1 control, 7 alloy maps
python3 tools/check_availability_constraints.py --oracle scripts/sim/league/availability_constraints.gd → ok
python3 tools/check_availability_constraints.py --alloy tools/formal/availability/model.als → ok
python3 tools/check_constraints_all.py --check --strict            → 10 registries, 101 facts, 0 pending
python3 tools/check_alloy.py --jar alloy.jar --model tools/formal/availability/model.als \
  --broken-from data/availability_plants.json
  → model clean and satisfiable; 7 broken variant(s) caught
    (adds ban_stranded, accumulation_crosses_association)
```

### Lint

```text
python3 tools/lint_arch.py            → arch-lint OK
python3 tools/lint_no_comments.py     → 578 in-scope files comment-free
python3 tools/lint_docs_words.py      → all docs ≤ 500 words
python3 tools/select_impacted_tests.py --check-complete → impact map complete
```

## Acceptance walk

- A Premier League two-match ban on a Championship club re-scopes to `CH`, keeps
  `matches_left = 2`, empties the Championship XI and frees the PL XI, and the
  STATUS line reads `BAN · CHAMPIONSHIP · BACK …` with no `BACK AFTER SEASON`.
- A red ban on a player sold to La Liga re-scopes to `LL` and keeps its count; a
  yellow-accumulation ban sold abroad voids.
- A UEFA ban re-scopes across the UCL/UEL/UECL pool and lapses when the club
  drops out of Europe at the boundary.
- A plant `<competition>` a club does not play trips `C-AVAIL-08`; a duplicated
  same-family row trips `C-AVAIL-09`; a row owned by a different club trips
  `C-AVAIL-10`; a yellow ban in another association trips `C-AVAIL-11`.

## Notes

- New shared module `scripts/sim/shared/ban_scope.gd` is the one re-scope engine
  the market (`MarketContracts.rehome`) and the league (`SeasonSettle`,
  `SeasonArchive.settle_bans`, the rollover `ban_scope` step) share, so the ban
  and the pitch cannot disagree.
- `league_absence` still keys on `(player, competition)`; a re-scope moves the row
  or merges into the target family (`MAX(matches_left, …)`), never duplicating it.
- Wiki pages updated in the same change (Suspensions, Season, Transfers,
  Multi-season, Domestic cups and supercups, UEFA, Availability constraints, both
  UX dashboards) plus DR-20261130-05 and the Design Changelog.
- Feature-shaped issue without a desktop/mobile play session in this run; the
  surface is headless-proved. A UX playtest screenshot pass can follow on the PR.
