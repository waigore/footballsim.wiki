# Evidence — issue #425 (container: #426, #427, #428, #429, #430)

- Issue: https://github.com/waigore/footballsim/issues/425
- Sub-issues: [#426](https://github.com/waigore/footballsim/issues/426) club id
  remap, [#427](https://github.com/waigore/footballsim/issues/427) player UUIDs,
  [#428](https://github.com/waigore/footballsim/issues/428) data-access CI,
  [#429](https://github.com/waigore/footballsim/issues/429) runtime cutover,
  [#430](https://github.com/waigore/footballsim/issues/430) wiki Design Record.
- PRs: [footballsim#461](https://github.com/waigore/footballsim/pull/461) (merged 2026-11-28)
- Platform(s) exercised: Linux x86_64 headless (Godot 4.7.2) and an Xvfb window
  at 1600 × 900 for the picker shot
- Design: [DR-20261128-16](dr-20261128-16)

## Expected

1. Every shipped club carries a country-stable id; no bare or
   competition-prefixed club id remains.
2. Suffixes are stable across rebuilds; ids survive promotion and relegation.
3. Every shipped player id is a unique UUID that embeds no club.
4. Seed verify fails on a bad id shape, a collision, `id == abbr` or a broken
   foreign key.
5. CI fails if a data-access API looks a club up by abbreviation or treats a
   player key as non-UUID; display reads of `abbr` stay allowed.
6. Runtime defaults, manager profiles and fixtures key by the new ids; the
   desktop smoke path starts a match with them.
7. The wiki records the scheme and the changelog lists it.

## Proof

### Remap and rebuild

```text
$ python tools/pl_snapshot.py remap --bump-version
remapped 172 clubs and 4309 players; db_version 9
$ python tools/pl_snapshot.py build
seed data/pl_seed.sqlite: 8 competitions, 172 clubs, 4309 players,
  2846720 bytes, db_version 9
$ python tools/pl_snapshot.py verify
seed: 8 competitions, 172 clubs, 4309 players, starters 1892
  metadata {'schema_version': '3', 'db_version': '9', ...}
verify: OK
```

The snapshot carries four countries — `ENG`, `WAL`, `ESP`, `GER` — and the
repeated abbreviations resolve per country:

```text
ENG-MUN1  MUN  Manchester United        WAL-CAR1  CAR  Cardiff City
ENG-NEW1  NEW  Newcastle United         ENG-CAR1  CAR  Carlisle United
WAL-NEW1  NEW  Newport County          ESP-BAR1  BAR  Barcelona
ENG-BAR1  BAR  Barnsley                ENG-BAR2  BAR  Barnet
```

### Data-access guardrail (#428)

```text
$ python tools/lint_data_ids.py --self-test
self-test: 7 bad samples caught, 5 good samples allowed
$ python tools/lint_data_ids.py
data ids: OK (206 scripts)
```

The self-test proves both halves: `WHERE abbr =`, a `club_by_abbr` helper, a
player id built from a club id and a club id assembled from an abbreviation all
fail, while `club["abbr"]` display reads and `player_by_name` pass. CI runs the
lint, its self-test and `pl_snapshot verify` in the new `data-ids` job.

### Tests and smokes (#429)

```text
$ gd-tools test --parallel 4 --timeout 240
1038 passed, 0 failed   (146.9 s)

$ python tools/lint_arch.py --require-rules-tests      arch-lint OK
$ python tools/lint_no_comments.py                     All 289 in-scope files clean
$ python tools/lint_tools_hygiene.py                   All 50 tools filenames clean
$ python tools/lint_docs_words.py                      All 12 docs ≤ 500 words
$ godot --headless --path . --script res://tools/smoke/all_leagues.gd
SMOKE2 OK leagues=8 start=2026-08-08 end=2026-09-01 days=24 steps=4 played=288
```

`tools/e2e_smoke.gd` boots on the new ids (`SMOKE kickoff ENG-MUN1 v ENG-MCI1`)
and reaches the 210 s wall budget on this host; the untouched `main` tree fails
the same way on the same machine at the same 86–87th-minute clock, so the wall
budget is the host, not the change. GitHub's runner is the gate.

New seed acceptance checks live in `tests/test_pl_seed.gd`:
`test_club_ids_are_country_stable` pins the id shape, the country prefix,
`id != abbr`, `ENG-MUN1 → MUN`, `WAL-CAR1 → Cardiff City`, and
`test_player_ids_are_uuids_detached_from_the_club` pins the UUID shape,
uniqueness and the absence of a club inside every shipped player id (4309).

### Display is unchanged (#426 UX)

The fixture picker still prints the three-letter codes (`MUN`, `MCI`) with the
full club names beside them, and every table still reads the club's name:

![fixture picker at 1600 × 900](images/issue-425-fixture-picker.png)

Capture: `xvfb-run -a godot --path . --resolution 1600x900 --script res://tools/ux_desktop_shots.gd`
(`ui266_fixture_picker_desktop`).

### Wiki (#430)

- Record: [DR-20261128-16](dr-20261128-16)
- Design Changelog: first entry
- `docs/data.md` points at the record and documents `remap`.

## Notes

The `db_version` bump to 9 replaces the cached seed and clears in-sim stats,
which the pack accepts. Leagues, tables, fixtures and squads otherwise read
exactly as before: only the identity strings changed.
