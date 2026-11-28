# Evidence — issue #434

- Issue: https://github.com/waigore/footballsim/issues/434 (container #433)
- PRs: [footballsim#460](https://github.com/waigore/footballsim/pull/460), [footballsim#463](https://github.com/waigore/footballsim/pull/463) (repo docs)
- Wiki: pushed to `master` as `55ab268`
- Design: [DR-20261128-15](dr-20261128-15)
- Platform(s) exercised: none — documentation only, so no screen and no runtime
  path is claimed

## Expected

From the issue's acceptance list:

1. Rules and UX pages describe the agreed 2026/27 behaviour in plain English.
2. Design Record accepted and linked from the Changelog.
3. Season / deferred / non-goal wording no longer contradicts playable UEFA club
   competitions.
4. Wiki updated if rules change (follow-up confirmed).

## What was written

| Page | Change |
|------|--------|
| [UEFA club competitions](uefa) | New rules SoT: frozen access list, entrants and stub policy, champions and league paths with their drops, league phase, knockouts, draws, calendar, and what Europe does not do |
| [UX — Europe](europe) | New UX SoT: hub, league phase, qualifying with drop badges, bracket, draw ceremony, continental podium, navigation, where Europe meets the domestic pages, the New League toggle |
| [DR-20261128-15](dr-20261128-15) | New record: Europe is three tournaments on the domestic clock, frozen at 2026/27 |
| [Design Changelog](design-changelog) | Newest-first entry for the record |
| [Design Records](design-records) | Index row |
| [Season](season) | §Standings: a European place is an **entry**, not only a place count. §Out of scope no longer lists the continental tournaments with domestic cups |
| [Simulation rules](simulation-rules) | New domain row |
| [UX](ux) | New Europe screen row |
| [UX — League season](ux/league-season) | Rules pointer; the New League wizard's `EUROPE` toggle named in the screens table |
| `docs/deferred.md` | The out-of-scope row reads **domestic** cups and supercups; a new row carries the continental tournaments and the record (#463) |
| `docs/requirements.md` | Licensed-data non-goal names the stub policy |

## How the rules were grounded

The access lists and formats are cited from the published 2026/27 regulations and
season pages rather than invented:

- The three competitions' association allocations, entry rounds and the transfer
  of losers between them (UCL → UEL → UECL), with the counts of teams entering
  and advancing at each round.
- The 36-club league phase in all three, eight matches each in the UCL and UEL and
  six in the UECL, top eight straight to the round of 16, 9th–24th into the
  knockout play-off, 25th–36th out.
- The real 2025/26 qualifiers for England, Spain, Germany and Italy.

UEFA's longer league-phase tiebreak list (away goals, wins, away wins,
disciplinary points, club coefficient) is explicitly **not** modelled, and the
page says so instead of implying a fuller sort.

## Verification

```text
$ python tools/lint_docs_words.py
docs/testing.md         500  ok
...
All 12 docs ≤ 500 words.
```

Every relative wiki link on the new pages resolves to a page in the wiki
(`uefa.md`, `ux/europe.md`, `dr-20261128-15.md`, `season.md`,
`simulation-rules.md`, `ux/league-season.md`, `design-records.md`,
`design-changelog.md`).

## Correction

The first pass claimed the `docs/deferred.md` split landed in #460. It did not:
the new rows were dropped when the file was re-trimmed for the 500-word budget, and
only the "Already live" word trims survived into the merge. #463 lands the split
itself — `Domestic cups, supercups` in one row and the continental tournaments in
their own — one minute after the issue was returned to `todo`. `main` now reads:

```text
| Domestic cups, supercups, transfers, finances, training, second season in one save, mid-season seed refresh of a save | Season Out of scope (v1); DR-20261124-01 |
| UEFA club competitions (UCL / UEL / UECL) | Rules accepted (DR-20261128-15); [code #433](...) |
```

## What this does not do

The code workstreams — data (#435), sim (#436) and UX (#437) — are untouched.
They stay blocked on #420, as #433's comment requires: the access list's Italian
places need `SA` clubs, and three of the UCL's 36 league-phase teams are Serie A
sides.
