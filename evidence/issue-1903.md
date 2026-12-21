# Evidence — issue #1903

- Issue: https://github.com/waigore/footballsim/issues/1903
- Parent: https://github.com/waigore/footballsim/issues/1902
- Docs PR: https://github.com/waigore/footballsim/pull/2162 (merged)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261221-01
- Platform(s) exercised: none — documentation only

## Expected

The wiki and the short in-repo notes name Poland as a licensed nation and
document Ekstraklasa and I liga, the I liga 3rd–6th single-leg play-offs, the
64-club all-in-round-1 Puchar Polski, the August straight-to-penalties
Superpuchar Polski, PZPN head-to-head tiebreaks, EU/EEA registration rules and
windows, and UEFA rank-15 access. The design record is linked from the Poland
container theme.

## Proof

No screenshots. This issue is the written rules, not a playable build.

### Wiki pages

| Topic | Page |
|-------|------|
| Design record | https://github.com/waigore/footballsim/wiki/dr-20261221-01 |
| Rules index | https://github.com/waigore/footballsim/wiki/simulation-rules |
| Design records index | https://github.com/waigore/footballsim/wiki/design-records |
| Design changelog | https://github.com/waigore/footballsim/wiki/design-changelog |
| Season and pyramid | https://github.com/waigore/footballsim/wiki/season |
| Domestic cups | https://github.com/waigore/footballsim/wiki/domestic-cups |
| UEFA access | https://github.com/waigore/footballsim/wiki/uefa |
| Registration | https://github.com/waigore/footballsim/wiki/registration |

What those pages now say:

- Ekstraklasa is 18 clubs over 34 matchdays with no split. 16th–18th go down
  directly.
- I liga is 18 clubs over 34 matchdays with no split. 1st and 2nd go up, and
  3rd–6th play single-leg semi-finals (3rd hosts 6th, 4th hosts 5th) and a
  single-leg final hosted by the higher regular-season seed, extra time then
  penalties, for the third promotion place. The play-offs skip on an
  Ekstraklasa-only save. The bottom three read relegated on a closed floor,
  with no reserve sides in either league.
- The shared head-to-head mini-table is documented on Season §Standings with
  the Turkish and Polish chains as per-competition data and the house chain as
  the default: both-legs gate, mid-season fallback, one-pass non-recursion, at
  most one batch query, no away goals or decider match. Poland's chain is
  points, head-to-head points, head-to-head goal difference, head-to-head goals
  scored, overall goal difference, overall goals scored, club name.
- The Puchar Polski is a 64-club pure single-leg knockout with all 64 in round
  one (18 Ekstraklasa + 18 I liga + 28 II/III liga stubs), lower-tier hosting
  through the semi-finals, and a neutral final at PGE Narodowy, Warsaw, extra
  time then penalties. It fills the Europa League third qualifying main-path
  place, and an Ekstraklasa-only save still draws the seeded I liga clubs.
- The Superpuchar Polski is an August single-leg curtain-raiser between the
  Ekstraklasa champion and the Puchar Polski winner (league runner-up on a
  double), at the champion's ground, straight to penalties after 90 minutes.
  Season-one prior: Lech Poznań v Jagiellonia Białystok.
- PZPN rules: EU and EEA players are exempt, no labour-permit floor, the
  standard 25-man A-list with no foreign or non-EU cap on the list or the
  pitch, and the *Młodzieżowiec* under-22 scheme left out in v1. Windows are
  1 July–9 September and 18 January–27 February; later seasons use the same
  month-days and are labelled generated.
- UEFA rank 15 fills five places from Ekstraklasa and the Puchar Polski: 1st to
  the Champions League second qualifying round (champions path), 2nd to the
  Champions League second qualifying round (league path), the cup winner to
  the Europa League third qualifying main path, 3rd to the Conference League
  second qualifying main path slot 0, and 4th to slot 1. The five Polish stubs
  become real Ekstraklasa clubs; the four POL-POLR* stubs stay as the
  rank-movement reserve pool; season two refills the shape from the live table
  and cup.
- Left out of this version: playable II liga and III liga, the Młodzieżowiec
  incentive, head-to-head away goals, fair-play ranking, a decider match and
  women's leagues.

### Follow-up revision

The review found two documentation gaps, now fixed on the wiki:

- The Champions League, Europa League and Conference League qualifying tables
  on the UEFA page now follow the 2026/27 seed shape. Rank 15's five places
  match everywhere: the champion enters the Champions League second qualifying
  round (champions path), the runner-up enters the second qualifying round
  (league path), the Puchar Polski winner enters the Europa League third
  qualifying main path, and 3rd–4th enter the Conference League second
  qualifying main path.
- The Poland design record now says the Puchar Polski round one is 32 ties
  (64 clubs), matching the domestic cups page.

### In-repo docs

`docs/deferred.md` names Poland's Ekstraklasa / I liga pyramid and cups as
documented ahead of the seed, pointing at `DR-20261221-01` and #1902
(https://github.com/waigore/footballsim/pull/2162, merged). The seed still holds the
fourteen nations that have landed; `docs/data.md` will name Poland as shipped
when the data issue lands (#1904).

## Notes

The parent container is still open. Data (#1904), simulation (#1905) and
screens (#1906) are separate issues. Formal checks stay on the simulation
issue. Container: https://github.com/waigore/footballsim/issues/1902

Status: ready for review.
