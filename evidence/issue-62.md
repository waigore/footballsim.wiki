# Evidence — issue #62

- Issue: https://github.com/waigore/footballsim/issues/62
- PRs: https://github.com/waigore/footballsim/pull/65
- Platform(s) exercised: Linux desktop (headless suites)

## Expected

Auto-simmed matches get readable reports: score plus synthetic scorers, assists
and cards from position priors, seeded and stable, persisted and reopened as
historical reports.

## Proof

```text
full season: goal 1290, assist 774, yellow 1355, red 26
per match:   ~3.4 goals, ~2.0 assists, ~3.6 yellows, ~0.07 reds
```

- `test_match_events` proves: a seed reproduces the same report while another
  seed differs; a 4-goal side gets exactly four goal events with scorers from
  its XI; over 60 seeds the front line outscores the back line by more than 3:1
  and cards favour the defensive roles by more than 2:1; every event names a
  player from the XI with a minute between 1 and 90.
- `test_league_ui` proves a played fixture reopens as a report with events.

## Notes

Priors are documented in [DR-20261124-01](dr-20261124-01): ST 44% of goals,
wingers 15% each, CAM 11%, pivots 7%, full-backs 3%, centre-backs 1%; 62% of
goals carry an assist; ~1.8 yellows and a 4% red chance per side. Watched
matches keep engine-authored events instead.
