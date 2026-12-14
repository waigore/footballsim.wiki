# Evidence — #1669 Transfer Negotiations open/closed layout clarity

Container for #1670 (view model and field copy) and #1671 (open and outcome
sheet layouts). Fix PRs: [#1693](https://github.com/waigore/footballsim/pull/1693)
and the revisions [#1700](https://github.com/waigore/footballsim/pull/1700) and
[#1703](https://github.com/waigore/footballsim/pull/1703).

## Expected outcome

- A **live** war reads as an auction: `OPEN · CLOSES <date>`, a seller card
  reading `SELLER · ASK`, `BIDS · N LIVE`, bubbles whose width is the fee share
  of the war's top bid, with `LEAD`,
  versus-ask (`AT ASK` or `+£1.2M (+5%)` / `−£0.6M (−3%)`), `SELECTED` and the
  terminal bid state. No seller fit score and no raw ids.
- A **settled** war reads as an outcome: `SOLD · <settle date>`, seller → buyer
  with both flags, one metrics band (`ASK`, `FEE`, signed delta), and a full-width
  `OPEN DEAL` door into the winning deal.
- **Collapsed** and **blocked** wars share the outcome card with their own
  headline and no `OPEN DEAL`. Collapse reasons read `NO BIDS`, `SEASON ENDED`,
  `NO VALID BID REMAINED`, `TERMS COULD NOT BE SIGNED` and `BIDDING COLLAPSED`;
  a blocked war reads `THIS PLAYER IS VETOED FOR EVERY BUYER THIS WINDOW`.
  Closed states never paint `BIDS`, `N LIVE`, bid bubbles, the god `···` menu or
  a future `CLOSES` date.
- The timeline maps events to `OPENED` / `JOINED` / `RAISED` / `WITHDREW` /
  `SOLD` / `COLLAPSED` / `BLOCKED`; `WITHDREW` and `SOLD` name the buyer only,
  and `SOLD` never shows a raw deal id.

## Captures

| Pose | Image | Notes |
|------|-------|-------|
| Live war, 1600×900 | [ux-20261214-league-war-open](images/ux-20261214-league-war-open.png) | Two live bids, `LEAD` and versus-ask notes; no fit score |
| Sold war, 1600×900 | [ux-20261214-league-war-outcome](images/ux-20261214-league-war-outcome.png) | Seller → buyer, ASK/FEE/delta, enabled `OPEN DEAL` |

Phone-width geometry is exercised in the suite at 360×640 (`layout` returns
items inside the viewport, seller stacks above a full-width bid lane, outcome
card and `OPEN DEAL` are full content width). Captures above were taken from
the macOS desktop build at 1600×900.

CI captures of the catalogue screens the shared board change touches:

| Screen | Image | SHA-256 |
|--------|-------|---------|
| `league-transfers` | [ux-20261214-league-transfers](images/ux-20261214-league-transfers.png) | `a50241bc…b3ac` |
| `league-jobs` | [ux-20261214-league-jobs](images/ux-20261214-league-jobs.png) | `606d22ff…ca96` |

## Logs

```text
gd-tools test --coverage --parallel 4 --timeout 240 \
  tests/test_league_sheets.gd tests/test_market_registration.gd \
  tests/test_market_ui.gd tests/test_player_name_holds.gd \
  tests/test_ui_body_board.gd tests/test_wiki_screen.gd
[OK] All 254 test(s) passed.

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (100% vs 80% required)

python tools/lint/lint_arch.py                       OK
python tools/lint/lint_ui.py                         OK
python tools/lint/lint_market_rows.py                OK
python tools/lint/lint_no_comments.py                OK
python tools/lint/lint_entity_doors.py               OK
python tools/lint/lint_sticky_heads.py               OK
python tools/lint/lint_dupes.py --base origin/main   OK
python tools/lint/lint_tools_hygiene.py              OK
python tools/ux_vlm/test_catalogue.py                OK
```

## Platforms exercised

- macOS desktop build, 1600×900 (captures above).
- Headless suite, 360×640 phone width and 1600×900 desktop width for the
  layout geometry.
