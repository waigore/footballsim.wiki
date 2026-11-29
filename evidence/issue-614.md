# Evidence — issue #614

- Issue: https://github.com/waigore/footballsim/issues/614
- Container: #613 (transfer bidding wars)
- PRs: none — this level is wiki and Design Record only, so there is no code PR
  to merge. The wiki push is the deliverable.
- Platform(s) exercised: none at runtime. Docs only; desktop and mobile are
  unaffected.
- Design Record: [DR-20261129-05](dr-20261129-05)
- New page: [UX — Transfer hub](transfer-hub)

## Expected

From the issue:

- `transfer-hub.md` exists and the `ux.md` link resolves.
- The Design Record is accepted and linked from Simulation rules, Design
  Records and the Design Changelog.
- The record pins the seven settled decisions on #613 and both weight matrices
  with signs.
- The record pins the tunables and the seed-salt registry (0–11 taken, wars
  reserve 20–39).
- Transfers and Market AI describe wars instead of the same-day exclusive seal.
- UX — Transfer hub describes the shipped hub and the new `LIVE INTEREST` band
  and war inspector doors.

## Proof

### Logs

```
$ python3 - <<'PY'   # every wiki link in the changed pages resolves
pages: transfer-hub.md dr-20261129-05.md transfers.md market-ai.md
links checked: 67
missing targets: 0
PY
```

```
$ ls -1 transfer-hub.md dr-20261129-05.md Market-constraints.md
Market-constraints.md
dr-20261129-05.md
transfer-hub.md

$ grep -n "transfer-hub" ux.md
29:| Transfer market | [UX — Transfer hub](transfer-hub) | ... |
46:| Follow the market | [transfer-hub](transfer-hub) | hub → left panel `TRANSFERS` → ... war sheet → force winner / block window |

$ grep -n "DR-20261129-05" design-records.md design-changelog.md simulation-rules.md transfers.md market-ai.md
design-records.md:8  design-changelog.md:1  simulation-rules.md:24
transfers.md (records row, wars section, war verbs)  market-ai.md (Wars section)
```

### Screenshots

None: no player-facing surface ships in this level. The hub page describes the
hub as it is, and the war surfaces are marked **not yet shipped** with the level
that lands them (#618).

## Notes

- The hub page reads the shipped code rather than the capture pack: the four
  bands and their row caps (8 news, 8 free agents, 6 movers), the feed sheet's
  `MARKET NEWS` header and 100-item cap, the inspector's `TERMS` / `VALIDATION` /
  `TIMELINE` blocks, the seven validator rows with their reason codes, and the
  `FORCE` / `BLOCK` / `REWRITE` doors with their disabled reasons.
- The war addition is a signed-off contract, not shipped behaviour: it is one
  section at the foot of the page, and the record marks every later level.
- The seven settled decisions on #613 are pinned one-to-one in the record's
  Ambiguity list; the two matrices are tables with explicit signs; the tunables
  are a data table for `data/market_rules.json`; the salt registry lists 20–29
  and reserves 30–39 for the later levels.
- The market's own page history, the closed-window line and the free-agent
  exception are stated once each, so later levels add the war band without
  re-describing the hub.
