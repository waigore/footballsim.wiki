# Evidence — issue #456

- Issue: https://github.com/waigore/footballsim/issues/456
- PRs: https://github.com/waigore/footballsim/pull/462 (merged)
- Platform(s) exercised: wiki (no runtime surface)

## Expected
Simulation rules and UX source of truth for the domestic cups and supercups, a
Design Record that lifts cups out of Season's out-of-scope note, and the Season,
UEFA and index pages made consistent with it.

## Proof

### Pages written
- [Domestic cups and supercups](domestic-cups) — entrants, stubs, priors, round-by-round formats, tie rules, calendar, Europe slots, out of scope.
- [UX — Cups](ux/cups) — cups hub, cup hub, bracket, draw ceremony, wizard toggles, podium, touch and desktop.
- [DR-20261128-17](dr-20261128-17) — the accepted decision.
- [Design Records](design-records) and [Design Changelog](design-changelog) — index rows.
- [Season](season) — cups leave Out of scope and the Europe place-count note; the competitions list names them.
- [UEFA club competitions](uefa) — cup-winner slots now read from the domestic cups.
- [Simulation rules](simulation-rules) — domain row.
- [UX](ux) — Cups screen row and flow.

### Logs
```text
wiki push 55ab268.. (do not delete)
design-records.md: DR-20261128-17 row present
season.md: "domestic cups are not in this list either"
uefa.md: "Season one fills the access list's cup-winner slots"
```

## Notes
The design record was renumbered from 16 to 17 when a parallel agent took 16
for the club/player identity scheme. No wiki link points at the old number.
