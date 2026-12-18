# Evidence — issue #1887

- Issue: https://github.com/waigore/footballsim/issues/1887
- Parent: https://github.com/waigore/footballsim/issues/1886
- Docs PR: https://github.com/waigore/footballsim/pull/1944 (merged)
- Follow-up PR: https://github.com/waigore/footballsim/pull/2051 (merged)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-03
- Platform(s) exercised: none — documentation only

## Expected

The wiki and the short in-repo notes name Greece as the thirteenth nation.
They cover Super League 1 and Super League 2 (the three-way split and the
reserve B teams), the 50-club Greek Football Cup, the August Greek Super Cup,
the EPO non-EU and matchday rules and transfer windows, head-to-head tiebreaks,
and UEFA rank-12 access. The design record is linked from the Greece container
theme.

## Proof

No screenshots. This issue is the written rules, not a playable build.

### Wiki pages

| Topic | Page |
|-------|------|
| Design record | https://github.com/waigore/footballsim/wiki/dr-20261217-03 |
| Home | https://github.com/waigore/footballsim/wiki/Home |
| Rules index | https://github.com/waigore/footballsim/wiki/simulation-rules |
| Design records index | https://github.com/waigore/footballsim/wiki/design-records |
| Design changelog | https://github.com/waigore/footballsim/wiki/design-changelog |
| Season and pyramid | https://github.com/waigore/footballsim/wiki/season |
| Domestic cups | https://github.com/waigore/footballsim/wiki/domestic-cups |
| UEFA access | https://github.com/waigore/footballsim/wiki/uefa |
| Registration | https://github.com/waigore/footballsim/wiki/registration |
| Season geometry | https://github.com/waigore/footballsim/wiki/Season-geometry-constraints |

What those pages now say:

- Super League 1 is 14 clubs and 26 matchdays, then a locked three-way split.
  Places 1–4 keep full points. Places 5–8 start on half the regular-season
  points, rounded up. Places 9–14 keep full points, and 13th and 14th go down.
  The final order stays inside those bands.
- Super League 2 is one 16-club league over 30 matchdays. The top two eligible
  clubs go up. The bottom four read relegated on a closed floor that refills
  from senior Gamma Ethniki stubs. PAOK B, Olympiacos B and Asteras Tripolis B
  are reserves and cannot be promoted. A reserve in a promotion place passes
  that place down. If the senior club drops into Super League 2, the reserve
  leaves the floor reading relegated because the senior entered the tier.
- The Greek Football Cup is a 50-club knockout. Reserve teams stay out. The
  semi-finals are two legs. The final is one match at the Olympic Stadium in
  Athens. The Greek Super Cup is one August match at the same stadium: the
  league champion against the cup winner (or the cup runner-up if one club
  won both). Season one is AEK Athens against OFI.
- Tiebreaks, once every pair in the tied group has played both ways, run:
  points, head-to-head points, head-to-head goal difference, regular-season
  finish (Super League 1 after the split only), overall goal difference,
  goals scored, then club name. There is no extra decider match.
- EPO rules: EU and EEA players are exempt, and there is no work-permit floor.
  Super League 1 allows 25 senior slots and 8 non-EU players, at most 5 of
  them senior. Super League 2 allows 5 non-EU players. A matchday sheet in
  either league, the cup or the Super Cup allows at most 5 non-EU players.
  Windows are 1 July–11 September and 2 January–5 February.
- UEFA rank 12 fills five places from Super League 1 and the cup. The five
  Greek stub clubs become real Super League clubs. Live refill starts in
  season two.
- Left out of this version: a playable Gamma Ethniki, the 20-club cup league
  phase, a cup under-21 Greek on-pitch rule, and a barrage decider.

### In-repo docs

Merged https://github.com/waigore/footballsim/pull/1944 first, then corrected
by https://github.com/waigore/footballsim/pull/2051:

- `docs/data.md` names Greece as the thirteenth nation (Super League 1 and 2,
  Greek Football Cup and Greek Super Cup). The seed snapshot now holds
  thirteen nations, thirty-one leagues, 704 real clubs and twenty-eight
  domestic cups and supercups, including `GFC` and `GSC`.
- `docs/deferred.md` lists Greece among the live pyramids, says thirteen
  nations ship, and marks Greek Gamma Ethniki as cup stubs only.
- `docs/requirements.md` limits licensed data to the thirteen shipped pyramids
  and points at the Greece design record.

### Re-review fixes

- The season page no longer contradicts itself on reserve sides: PAOK B,
  Olympiacos B and Asteras Tripolis B never enter the Greek Football Cup,
  including after a senior club's relegation sends them out of the playable
  pyramid. This matches the design record and the domestic cups page.

## Notes

The parent container is still open. Data (#1888), simulation (#1889) and
screens (#1890) are separate issues. Formal checks stay on the simulation
issue. Container evidence: https://github.com/waigore/footballsim/wiki/evidence/issue-1886

Status: ready for review.
