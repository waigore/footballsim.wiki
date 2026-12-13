# Evidence — issue #1643

- Issue: https://github.com/waigore/footballsim/issues/1643
- PRs: #1650, #1651 (merged)
- Platform(s): desktop + phone layout suites

## Expected

Durable `interest_event` inbox captures followed-club injuries, suspensions,
transfer workings (respecting per-club masks) and manager/job news; ToI News
displays filterable cards with deep links; leaving marks items viewed.

## Proof

```text
gd-tools test tests/test_league_interest_news.gd
7 passed: injury/suspension capture, mask gating, poach both clubs, FFP,
view grouping/filters, sheet cards + deep link, viewed on leaving.
```
