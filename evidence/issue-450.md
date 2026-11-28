# Evidence — issue #450

- Issue: https://github.com/waigore/footballsim/issues/450
- PRs: https://github.com/waigore/footballsim/pull/547
- Platform(s) exercised: macOS arm64 (godot 4.7.2 headless + display); 1600x900
  and 913x411 @2x handset pose for the page.

## Expected

A seeded world season signs 100–150 deals; `every_day` and `fixture_days`
produce an identical transcript; a tick stays at or under 150 ms typical and
400 ms ceiling; no club enters a fixture date below 11 available plus a keeper;
the band/age/contract/form/position multipliers match at their boundaries; a
club evaluates about 50 candidates not the whole world; `LeagueSeason.rng` is
untouched; the page value equals the AI's valuation; `market_sim ai` prints a
season transcript that matches across clock modes; no club is stranded.

## Proof

### Valuation block (desktop 1600x900)

![player VALUE block at 1600x900](images/market-20261128-value-1600.png)

### Valuation block (phone 913x411 @2x)

![player VALUE block on a handset pose](images/market-20261128-value-phone-1826.png)

### Isolated run — both clock modes

```text
mode=fixture_days clubs=176 days=365 signed=119 fingerprint=1489840093 stranded=[] spread={'10-22m': 24, '22-45m': 21, '4.5-10m': 60, 'below 4.5m': 60} reasons={'ffp': 32, 'live_deal': 2, 'no_clearance': 6, 'not_at_club': 3, 'window_closed': 3}
mode=every_day    clubs=176 days=365 signed=119 fingerprint=1489840093 stranded=[] spread={'10-22m': 24, '22-45m': 21, '4.5-10m': 60, 'below 4.5m': 60} reasons={'ffp': 32, 'live_deal': 2, 'no_clearance': 6, 'not_at_club': 3, 'window_closed': 3}
```

Same fingerprint, same signed count, same deal ids — the two modes are one
transcript.

### Tick latency (a world season, 360 days, 234 clubs)

```text
ticks n=360 p50=1ms p95=63ms worst=123ms on 2026-08-17
```

Inside the 150 ms typical / 400 ms ceiling budget.

### Tests

`gd-tools test tests/test_market_ai.gd` — 14/14. The suite pins the band table
at every boundary, the age/contract/position multipliers, the form swing, the
wage floor and step, budget `= cash − reserve`, a short group raising a need,
the shortlist cap, a signed deal, a closed window signing nobody, the season
RNG untouched, both modes equal, the completeness top-up and the off switch.

## Notes

The wiki [Market AI](market-ai) page is the rules home; the shipped rate is
0.028 deals a club a day. [DR-20261128-40](dr-20261128-40) records the seams.
