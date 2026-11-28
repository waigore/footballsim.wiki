# Evidence — issue #439

- Issue: https://github.com/waigore/footballsim/issues/439
- PR: https://github.com/waigore/footballsim/pull/479 (merged 2026-11-28)
- Platform(s) exercised: not applicable — rules, wiki and docs only; no runtime surface changes

## Expected

From the issue's acceptance list:

- Season no longer lists transfers, finances or a second season as out of scope.
- Each new domain page exists and is linked from the Simulation rules table.
- The Design Records index and Changelog carry every spine decision.
- The Transfers page states the god posture: no club-manager career, no inbox, no "my club".
- `docs/deferred.md` and the requirements non-goals hold no transfers, finances or
  second-season entry.
- Cup-tied is stated as deferred, with registration per competition.
- The sandbox contract record lists the verbs, the allowlist rule and the injected fakes.
- No code: no script, scene or test file changes.
- Content gates are checked by a docs lint or a grep, not by eye.

## Proof

### Pages added

| Page | Domain |
|------|--------|
| `transfers.md` | the three records, deal lifecycle, loans, clauses, clearance, god verbs, cup-tied |
| `finances.md` | one pound unit, three displays, ledger, revenue, domestic FFP |
| `multi-season.md` | season-scoped schema, the rollover order, retirement, new-saves-only |
| `registration.md` | associations, windows, per-competition lists, homegrown, permits |
| `market-ai.md` | valuation bands, shortlists, activity, determinism, performance |
| `youth-intake.md` | intake shape, names, retirement, no development |
| `ux/transfer-hub.md` | hub, inspector, club and player surfaces, states, platform notes |

### Records added

`DR-20261128-23` … `DR-20261128-31` (nine), one per spine decision plus the
sandbox contract.

```text
$ grep -c "^## DR-20261128-3[01] \|^## DR-20261128-2[3-9] " design-changelog.md
9
$ grep -c "^| \[DR-20261128-3[01]\]\|^| \[DR-20261128-2[3-9]\]" design-records.md
9
```

### Content gates (grep, not by eye)

```text
$ awk "/## Out of scope/,/^The UEFA/" season.md | grep -iE "transfers|finances|second season"
(no excluded item)
$ grep -n "transfers, club finances or a second season" season.md
445:Nor are transfers, club finances or a second season: a save holds contracts,
```

```text
$ for p in transfers finances multi-season registration market-ai youth-intake; do
    test -f "$p.md" && grep -q "($p)" simulation-rules.md && echo "ok $p"; done
ok transfers
ok finances
ok multi-season
ok registration
ok market-ai
ok youth-intake
```

```text
$ grep -n "no club to manage, no inbox, no \"my club\"" transfers.md
15:- There is no club to manage, no inbox, no tasks and no "my club". The market is
```

### Repo docs gate

```text
$ git diff --stat origin/main...HEAD
 docs/deferred.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)

$ grep -n -i "transfers\|finances\|second season" docs/deferred.md
(no match)

$ sed -n '/## Non-goals/,$p' docs/requirements.md | grep -n -i "transfers\|finances\|second season"
(no match)

$ python3 tools/lint_docs_words.py
All 12 docs ≤ 500 words.
```

The one repo line change is the Deferred row: `Transfers, finances, training,
second season, mid-season refresh` becomes `Training, live data, mid-season seed
refresh`. The requirements non-goals needed no edit — they never carried such an
entry, which the grep above proves.

### Link gate

A link check over all 302 wiki pages resolves every new page and every record.
The check reports pre-existing gaps only (older evidence pages and the
`Pre-match` casing), none from this change.

### No code

`git diff --stat` names `docs/deferred.md` only. No `.gd` file, scene, test or
tool is touched.

## Notes

- The market is **not** built by this change. The domains are marked
  `specified` in the Simulation rules table and the UX page reads `specified —
  rules accepted`; the levels (#440–#454, #473) land the code.
- Cup-tied stays deferred on purpose: registration is per competition from the
  first season, so the later flip needs no schema change.
- The nine records are the spine every later level cites, which is why they are
  separate rather than one omnibus record.
