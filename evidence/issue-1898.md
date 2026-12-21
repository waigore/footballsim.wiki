# Evidence — issue #1898

- Issue: https://github.com/waigore/footballsim/issues/1898
- Parent: https://github.com/waigore/footballsim/issues/1897
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261221-02
- In-repo docs PRs: https://github.com/waigore/footballsim/pull/2210 and https://github.com/waigore/footballsim/pull/2217 (merged)
- Platform(s) exercised: none — documentation only

## Expected

The wiki and the short in-repo notes name Austria as the fifteenth shipped
nation and document the Austrian Bundesliga / 2. Liga pyramid, the 2026/27
full-points 6/6 split, the Austrian Conference League play-off, the four
reserve B-teams with the 2. Liga refill arithmetic, the 64-club all-in-R1
ÖFB-Cup (and no Supercup), EU/EEA registration rules with the
*Österreichertopf* omission note, the ÖFB windows, the Bundesliga head-to-head
tiebreaks (whole-season mini-table in the split bands), and UEFA rank-13
access. The design record is linked from the Austria container theme.

## Proof

No screenshots. This issue is the written rules, not a playable build.

### Wiki pages

| Topic | Page |
|-------|------|
| Design record | https://github.com/waigore/footballsim/wiki/dr-20261221-02 |
| Rules index | https://github.com/waigore/footballsim/wiki/simulation-rules |
| Design records index | https://github.com/waigore/footballsim/wiki/design-records |
| Design changelog | https://github.com/waigore/footballsim/wiki/design-changelog |
| Season, pyramid, split, play-off, B-teams, H2H | https://github.com/waigore/footballsim/wiki/season (§Austrian place bands) |
| Domestic cups | https://github.com/waigore/footballsim/wiki/domestic-cups |
| UEFA access | https://github.com/waigore/footballsim/wiki/uefa |
| Registration | https://github.com/waigore/footballsim/wiki/registration |
| Season geometry constraints | https://github.com/waigore/footballsim/wiki/Season-geometry-constraints |

What those pages now say:

- The Austrian Bundesliga (`ABL`) is 12 clubs: 22 matchdays, then two halves of
  six locked after matchday 22 (`abl_split_lock`), with every regular-season
  point carried in full (the old halving rule is abolished). Each band plays a
  double round-robin for 10 more matchdays (60 extra fixtures, 192 in all).
  Places 1–6 always sit above 7–12, 12th goes straight down, and the lock clears
  on rollover.
- The Austrian Conference League play-off runs after matchday 32 and the
  ÖFB-Cup final: the best Championship Group club from 4th down (cup winner
  excluded) gets the final bye; the next Championship Group club meets the best
  Qualification Group club over one leg hosted by the Qualification Group club;
  the bye club hosts leg one of the two-leg final; aggregate, extra time, then
  penalties, no away goals. The per-case table for every ÖFB-Cup winner finish
  (including 2. Liga or stub winners) is on Season §Austrian place bands.
- 2. Liga (`AL2`) is one 16-club league, 30 matchdays, no split. The first
  eligible club goes up, 14th–16th read `RELEGATED` on the closed floor, and the
  next season refills to 16 from senior Regionalliga `AUT-*` stubs:
  `refill = seniors lost (promoted + bottom-three seniors) + reserve exits − seniors gained (Bundesliga 12th)`.
- FC Liefering (Red Bull Salzburg's reserve), Rapid Wien II, Sturm Graz II and
  Austria Wien II (Young Violets) carry `reserve_of`: no promotion, excluded
  from the ÖFB-Cup, and a reserve whose senior drops in leaves reading
  `RELEGATED · SENIOR ENTERED THE TIER`.
- Head-to-head order for `ABL` / `AL2`: points, H2H points, H2H goal difference,
  H2H goals scored, overall goal difference, overall goals scored, total wins,
  away wins, away goals scored, then club name. In the split bands the mini-table
  counts all four season meetings per pair; the both-legs gate and mid-season
  fallback are documented, a three-or-more tie is sorted once, and there is no
  decider match.
- The ÖFB-Cup (`OFC`) is 64 clubs, all in round 1 (12 Bundesliga + 12 eligible
  2. Liga + 40 Regionalliga stubs; the four reserves are left out), single-leg
  through the semi-finals with lower-tier hosting, then a neutral final at
  Wörthersee Stadion, Klagenfurt, extra time then penalties. Austria ships no
  Supercup (discontinued in 2004), matching Scotland and Czechia.
- EU and EEA players are exempt; the standard 25-man list has no non-EU cap on
  the list or the pitch, and no labour-permit floor. The voluntary
  *Österreichertopf* TV-money bonus is left out of v1. ÖFB windows run
  23 June–3 September and 3 January–8 February.
- UEFA rank 13 season-one shape: 1st → Champions League play-off (champions
  path), 2nd → Champions League Q2 (league path), ÖFB-Cup winner → Europa
  League Q3 main path, 3rd → Conference League Q2 slot 0, play-off winner →
  Conference League Q2 slot 1 (`playoff` slot). The five `AUT` stubs become real
  Bundesliga clubs, and season two refills the same shape from the live table,
  cup and play-off.
- Season geometry constraints carry the Austria rows for `C-GEOM-05` (64-club
  ÖFB-Cup pool, no reserve sides, no Supercup), `C-GEOM-08` (Netherlands and
  Austria are the two `playoff` slot associations; Austrian bye/SF/final shape),
  `C-GEOM-10` (reserve sides and refill) and `C-GEOM-12` (6/6 split with two
  meetings per pair after matchday 22, every point carried, band-locked order).

### In-repo docs

`docs/data.md` lists Austria's `ABL`/`AL2` clubs and `OFC` cup and links
`DR-20261221-02`; `docs/deferred.md` names Austria among the sixteen shipped
nations and records that the Regionalliga is cup stubs and Austria has no Super
Cup. Those lines landed merged with PR #2210
(https://github.com/waigore/footballsim/pull/2210). Follow-up PR #2217
(https://github.com/waigore/footballsim/pull/2217) adds Austria (`AUT`) to the
live pyramids row under Already live in `docs/deferred.md` and updates the
`docs/requirements.md` non-goals to the sixteen shipped pyramids.

### Design record link

`DR-20261221-02` (theme `god-mode-season`) is listed on the Design Records
index and in the Design Changelog, and is the record linked from the Austria
container.

## Notes

Formal verification is N/A on this wiki issue; predicates are owned by the
Austrian simulation sub-issue (#1900). The parent container (#1897) and the
data/simulation/UX sub-issues (#1899, #1900, #1901) are tracked separately.

Status: ready for review.
