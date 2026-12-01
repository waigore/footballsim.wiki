# Evidence — issue #775

- Issue: https://github.com/waigore/footballsim/issues/775
- PRs: https://github.com/waigore/footballsim/pull/841
- Platform(s) exercised: desktop (Linux, xvfb 1600x900); the surfaces are shared Control trees so mobile reads the same.

## Expected

A club over the FFP line is embargoed, and a breach season books **six** points
once at the settle, into the league the club actually plays, applied once at the
next table start; a recovery before settle leaves no row; god can clear a pending
row; the team FINANCES block shows EMBARGO and PENDING; MARKET NEWS writes one
club-only line per state change.

## Proof

### Screenshots

![Arsenal FINANCES: EMBARGO · HEADROOM −£95.0M, PENDING −6 · NEXT SEASON, CLEAR PENDING −6 door](images/issue-775-team-finances.png)

The club page's FINANCES block after a forced breach and a settle: the live
**EMBARGO · HEADROOM −£95.0M**, the **PENDING −6 · NEXT SEASON** row read from the
`deduction_points` knob, and the confirm-once **CLEAR PENDING −6** door. The
league-hub chrome is unchanged ([issue-775-league-hub](images/issue-775-league-hub.png)),
so the `league-hub` screen still passes its rubric.

### Logs

```text
EXIT club=ENG-ARS1 embargo=true pending=6 headroom=-95000000
```

Capture tool: `tools/ffp_sanctions_shots.gd`
(`xvfb-run -a godot --path . --script res://tools/ffp_sanctions_shots.gd`).

## Notes

- The settle book step runs after prize/TV and the division moves and before the
  season index moves, reading the season that just ended; the month tick keeps
  the embargo live but never books.
- The row follows the club: booked against its domestic league and re-pointed
  and applied there at the target table start; cups and UEFA never take the hit.
- `CLEAR PENDING` voids one unapplied row in place (`voided`, `voided_on`, `god`)
  without lifting a live embargo.
- MARKET NEWS writes one club-only line per change (`ffp_embargo`, `ffp_lift`,
  `ffp_book`, `ffp_clear`) opening the club page; `club_finance.ffp_state`
  remembers the last state but the team page always derives the live one.
- Formal: `C-FFP-04`…`C-FFP-11` in the market registry, prose mirror, ownership,
  plants, oracle checks and the Alloy model with four broken variants.
