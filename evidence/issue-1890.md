# Evidence — issue #1890

- Issue: https://github.com/waigore/footballsim/issues/1890
- Parent: https://github.com/waigore/footballsim/issues/1886
- PRs: [#2014](https://github.com/waigore/footballsim/pull/2014), [#2023](https://github.com/waigore/footballsim/pull/2023), [#2022](https://github.com/waigore/footballsim/pull/2022) (all merged)
- Platform(s) exercised: desktop 1600×900 shots (macOS); mobile shares the same table, encyclopedia and registration paths

## Expected

Greece appears on every nation, league, cup, Super Cup, Europe and registration
surface at peer-nation parity: New League cascade, league hub and three-band
table dividers with the 5–8 halved-points cue, encyclopedia names, and Squad /
Lineup non-EU cues (`8 (5+3)` / `5` / matchday `5`).

## Proof

### Screenshots

League hub with Greece selected:

![League hub](images/issue-1890-league-hub-1600.png)

Super League table with three-band dividers:

![League table](images/issue-1890-league-table-1600.png)

Encyclopedia naming Greek competitions:

![Encyclopedia](images/issue-1890-encyclopedia-1600.png)

### UI suites

```text
$ gd-tools test tests/test_greece_ux_labels.gd \
    tests/test_greece_registration_ui.gd
(part of the 20/20 Greece suite run on #1889)
```

### Merged PRs

| Theme | PR |
|-------|----|
| Three-band table dividers | #2014 |
| Encyclopedia competition names | #2023 |
| Senior and matchday non-EU cues | #2022 |

## Notes

Status: ready for review.
Container evidence: https://github.com/waigore/footballsim/wiki/evidence/issue-1886
