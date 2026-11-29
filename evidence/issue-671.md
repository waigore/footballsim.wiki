# Evidence — issue #671

- Issue: https://github.com/waigore/footballsim/issues/671
- PRs: https://github.com/waigore/footballsim/pull/685 (merged), https://github.com/waigore/footballsim/pull/688 (merged, Tier B)
- Platform(s) exercised: macOS arm64 headless (Godot 4.7.2, Java 21 for the Tier C Alloy run). The change is sim-side with no new screen, so desktop and mobile run the same code.

## Expected

Stand up the lineup constraint domain — expected XI and OUT composition against
bans, injuries, registration and lists — separate from market eligibility. The
XI never fields an ineligible player with no exception; it fields nobody
unavailable unless fewer than eleven are fit; exactly one keeper when one is
fit; and the saved XI is the XI both outcome paths field. Registry and prose
mirror agree; planted breaches trip named predicates; the wiki gains a Lineup
constraints page and cross-links.

## Proof

### Registry + prose mirror

```text
$ python tools/check_lineup_constraints.py --check --plants --print-summary
4 predicates, 4 with tiers, 0 deferred, 5 plants, 1 controls, 3 alloy maps

$ python tools/check_lineup_constraints.py --self-test
self-test: the bad registry, plant, oracle and model shapes were caught

$ python tools/check_lineup_constraints.py --oracle scripts/sim/league/lineup_constraints.gd
$ python tools/check_lineup_constraints.py --alloy tools/formal/lineup/model.als
(no output — both exit 0)
```

### Tier A oracle + plants (the suite)

```text
$ gd-tools test tests/test_lineup_constraints.gd
[OK] All 15 test(s) passed.
```

The suite proves the clean XI is green, the ineligible-when-short case never
fields the ineligible player, the availability-only fallback is the only path
that fields an unavailable body, exactly one keeper when one is fit, the saved
XI matches both paths, and every plant trips its named predicate while the
must-miss control reports nothing.

### Tier C Alloy

```text
$ python tools/check_alloy.py --jar alloy.jar \
    --model tools/formal/lineup/model.als \
    --broken-from data/lineup_plants.json
alloy: model.als clean and satisfiable; 3 broken variant(s) caught
```

### The fix in `strongest_xi.gd`

Before: the pick built one bucket that held availability and eligibility
together and refilled the XI from it when fewer than eleven were fit, so a
cup-tied or unlisted player could take a slot. After: every ineligible player is
dropped before any refill; only the availability-only fallback can field an
injured or suspended body, and only when the fit list is short of eleven.

### Impacted suites and patch coverage

```text
Impacted tier-1 selection (119 suites) — all pass.
Patch coverage vs origin/main: 88% (gate 80%).
```

### Tier B fuzz (PR #688)

```text
$ gd-tools test tests/test_lineup_fuzz.gd
[OK] All 2 test(s) passed.
```

A seeded corpus of eligibility and availability masks proves the pick never
fields an ineligible or unavailable player and holds exactly one keeper when one
is fit; a same-seed run reproduces the same masks. Runs on CI tier 2, never the
merge gate.

## Notes

- Behavior is sim-side on both paths: `StrongestXI.apply` (Watch) and
  `StrongestXI.pick` (Auto and the pre-match briefing) read the same pick.
- The wiki side ships as `Lineup constraints` plus cross-links from Season,
  Registration and Suspensions.
- The domain cites market eligibility and availability by id; cross-domain
  resolution lands with the ownership map in #676, so citations are
  shape-checked here until it lands.

## Revision (2026-11-29) — reviewer defects fixed

Review returned the issue because the registry's keeper rule said "eligible"
while the picker, the check and the page require a keeper who is also
available, and because `C-LINEUP-04` was marked Tier B without the seeded check
ever comparing the saved XI.

- `C-LINEUP-03` now reads "eligible and available". A new Tier A test
  (`test_an_unavailable_keeper_does_not_count_as_the_one_keeper`) suspends one
  of two keepers and requires the fit keeper to fill the slot.
- `tests/test_lineup_fuzz.gd` now applies the XI and compares the saved rows
  with `StrongestXI.pick` and `PreMatchModel`, with a drift control that must
  fail. The Tier A drift test remains.

Revision PR: https://github.com/waigore/footballsim/pull/699 (merged 2026-11-29)

```text
$ python3 tools/check_lineup_constraints.py --check --print-summary
4 predicates, 4 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/check_lineup_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 5 plants, 1 controls, 3 alloy maps
$ gd-tools test tests/test_lineup_constraints.gd tests/test_lineup_fuzz.gd
[OK] All 19 test(s) passed.
```
