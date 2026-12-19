# Evidence — issue #1908

- Issue: https://github.com/waigore/footballsim/issues/1908
- Parent: https://github.com/waigore/footballsim/issues/1907
- Docs PR: https://github.com/waigore/footballsim/pull/2058 (merged)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261219-01
- Platform(s) exercised: none — documentation only

## Expected

The wiki and the short in-repo notes name Norway as a licensed nation and
document Eliteserien and OBOS-ligaen on their March–November calendar year, the
August–May 64-club NM Cupen, the cross-cycle June UEFA handoff, the NFF max-9
non-locally-trained quota and windows, the GD → GF → head-to-head order, and
UEFA rank-11 access. The design record is linked from the Norway container
theme.

## Proof

No screenshots. This issue is the written rules, not a playable build.

### Wiki pages

| Topic | Page |
|-------|------|
| Design record | https://github.com/waigore/footballsim/wiki/dr-20261219-01 |
| Home | https://github.com/waigore/footballsim/wiki/Home |
| Rules index | https://github.com/waigore/footballsim/wiki/simulation-rules |
| Design records index | https://github.com/waigore/footballsim/wiki/design-records |
| Design changelog | https://github.com/waigore/footballsim/wiki/design-changelog |
| Season and pyramid | https://github.com/waigore/footballsim/wiki/season |
| Domestic cups | https://github.com/waigore/footballsim/wiki/domestic-cups |
| UEFA access | https://github.com/waigore/footballsim/wiki/uefa |
| Registration | https://github.com/waigore/footballsim/wiki/registration |
| Multi-season and rollover | https://github.com/waigore/footballsim/wiki/multi-season |
| Season geometry | https://github.com/waigore/footballsim/wiki/Season-geometry-constraints |

What those pages now say:

- Eliteserien is 16 clubs over 30 matchdays on a March–November calendar year,
  with no split. 15th and 16th are relegated directly, and 14th enters a
  two-leg promotion/relegation final.
- OBOS-ligaen is one 16-club league over 30 matchdays on the same calendar.
  The top two go up. 3rd–6th play a single-leg step-ladder inside the higher
  place (5th hosts 6th, then 4th, then 3rd), and the round 3 winner meets
  Eliteserien's 14th over two legs: step-ladder winner hosts leg one,
  Eliteserien hosts leg two, aggregate then extra time then penalties, no away
  goals. The swap is conditional, so both leagues stay at 16. The bottom two
  read relegated on a closed floor, and neither league carries reserve sides.
- Tiebreaks run points, overall goal difference, overall goals for,
  head-to-head points, head-to-head goal difference, head-to-head goals for,
  then club name. The head-to-head mini-table is read only when the first three
  steps are all level, which is at most one batch query.
- The NM Cupen is a 64-club pure knockout on the August–May autumn–spring
  calendar: all 64 enter round 1 (16 Eliteserien + 16 OBOS-ligaen + 32
  PostNord-ligaen stubs), the lower-tier club hosts through the semi-finals,
  and the final is one neutral match at Ullevaal Stadion, Oslo, with extra time
  then penalties. Norway has no Super Cup (*Mesterfinalen* inactive since 2018).
- The season cycle splits: Eliteserien and OBOS-ligaen settle and roll in
  December, while the NM Cupen and the other European competitions roll in
  June. Each cycle is scoped to its own competitions and clubs on one monotonic
  clock. The June European rollover reads the most recently completed
  Eliteserien archive table together with the May NM Cupen winner, and the
  Rules & qualification projection performs the same lookup so `C-UEFA-10`
  holds.
- NFF rules: there is no non-EU cap and no work-permit floor; any player
  trained abroad, EU and EEA nationals included, counts toward the quota. The
  A-list is 25 with at most 9 non-locally-trained players (at least 16
  Norwegian or association-trained, under-21 Norwegian-trained exempt above
  25). An over-cap signing lands unregistered with `non_local_cap`, and the
  club repairs at window close while keeping two goalkeepers and its local
  floors. Windows are 30 January–31 March and 24 July–31 August.
- UEFA rank 11 fills five places from Eliteserien and the NM Cupen: 1st to the
  Champions League play-off (champions path), 2nd to the Champions League third
  qualifying round (league path), the cup winner to the Europa League play-off,
  3rd to the Europa League second qualifying round, and 4th to the Conference
  League second qualifying main path. The five Norwegian stubs become real
  Eliteserien clubs; live refill starts in season two through the cross-cycle
  lookup.
- Left out of this version: a playable PostNord-ligaen, the OBOS-ligaen 14th
  place 2. divisjon barrage, *Mesterfinalen*, and women's leagues.

### In-repo docs

`docs/deferred.md` now names the Eliteserien / OBOS-ligaen pyramid as designed
and documented ahead of the seed, pointing at `DR-20261219-01` and #1907
(https://github.com/waigore/footballsim/pull/2058, merged `b3c7c3eb`). The seed
still holds thirteen nations, which stays correct until the Norway data issue
lands; `docs/data.md` will name Norway as shipped at that point, as the issue
asks.

## Notes

The parent container is still open. Data (#1909), simulation (#1910) and
screens (#1911) are separate issues. Formal checks stay on the simulation
issue. Container: https://github.com/waigore/footballsim/issues/1907

Revision: the Norway NFF wording on Registration, Season and the design record
now states that there is no non-EU cap and that EU/EEA players trained abroad
count toward the 9 non-locally-trained places. The cycle note on Season now
distinguishes a league-only Norway save (one cycle) from a Norway save that
includes the NM Cupen (two cycles), matching Multi-season.

Status: ready for review.
