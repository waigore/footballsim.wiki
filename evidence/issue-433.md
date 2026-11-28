# Evidence — issue #433

- Issue: https://github.com/waigore/footballsim/issues/433
- PRs: [#474](https://github.com/waigore/footballsim/pull/474) (data), [#476](https://github.com/waigore/footballsim/pull/476) (sim, stacked), [#482](https://github.com/waigore/footballsim/pull/482) (sim fixes), [#485](https://github.com/waigore/footballsim/pull/485) (UX)
- Platforms exercised: Linux desktop 1600x900; phone pose 913x411 (touch)

## Expected

The three UEFA club competitions run beside domestic football on the shared
calendar, with full UEFA paths and broadcast-style UX.

## Sub-issues

| Issue | Workstream | Evidence |
|-------|------------|----------|
| #434 | Wiki rules, UX and Design Record | [issue-434](issue-434) |
| #435 | Data: competitions, entrants and stubs | [issue-435](issue-435) |
| #436 | Sim: path, draws, league phase, knockouts | [issue-436](issue-436) |
| #437 | UX: Europe hub, stages, calendar, draws | [issue-437](issue-437) |

## Proof

- Acceptance «player can run UCL, UEL and UECL beside domestic football on desktop
  and mobile»: the three competitions boot on the shared clock, the full season
  crowns three winners (`tests/test_uefa_season.gd`), and the Europe hub, stage
  and draw screens are exercised on desktop and the phone pose in
  [issue-437](issue-437).
- Acceptance «sub-issues cover the agreed workstreams»: the table above; #434–#437
  are closed or in review.
- Acceptance «wiki updated for continental rules and UX»: [UEFA club
  competitions](uefa), [UX — Europe](europe) and
  [DR-20261128-15](dr-20261128-15), with Season and the deferred list corrected.

## Notes

The container closes after #437 merges; the rules and UX pages are already live.
