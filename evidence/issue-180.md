# Evidence — issue #180

- Issue: https://github.com/waigore/footballsim/issues/180
- PR: [#183](https://github.com/waigore/footballsim/pull/183) — results carry the
  hub's `CONTINUE`, and the header band never covers the title
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900
  (`chrome_scale = 1.250`, design space 1280×720), the handheld design space on
  the same window (730.7×411) and a design space narrower than a phone
  (426.7×240) as the stress pose. Suites and the smoke headless.
- Related: #163 owns the product-wide placement audit; this fix adds the
  RESULTS door and the title clearance, and keeps the same corner rule.

## Expected

- `RESULTS` after a settled fixture day shows `CONTINUE` top-right, the same
  placement as the hub.
- That `CONTINUE` runs the hub's season action: advance / settle the next day,
  open a pending watch, or reach the podium — including when RESULTS was opened
  from `STATS`.
- `BACK` on RESULTS stays the leave-this-sheet control and is not replaced.
- Header `BACK` / `CONTINUE` never cover the page title or kicker.

## Proof

### RESULTS carries the hub's CONTINUE

A settled day lands on `RESULTS` with `BACK` top-left, the gold `CONTINUE` in
the hub's corner (1116 + 140 = 1256 = the design width − 24), and the date
caption stopping 12 units short of the door:

![RESULTS, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-180-results-desktop.png)

The same door at the handheld design scale (`CONTINUE` at 566.7 + 140 = 706.7 =
730.7 − 24, caption ending at 554.7):

![RESULTS, handheld](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-180-results-phone.png)

The hub keeps its own door, unchanged:

![Hub, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-180-hub-desktop.png)

### The header band belongs to the title

The hub's title is the save's name. At the desktop and handheld sizes the name
fits whole; in a design space narrower than a phone the same name is shortened
with an ellipsis and stops at the door's edge instead of running under it:

![Hub, narrow design space](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-180-hub-narrow.png)

![Hub, handheld](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-180-hub-phone.png)

### Logs

The capture run prints the header geometry it laid out
(`tools/league_results_continue_shots.gd`):

```text
CHROME issue-180-hub-desktop vp=(1280.0, 720.0) back=[P: (24.0, 12.0), S: (96.0, 32.0)] continue=[P: (1116.0, 12.0), S: (140.0, 32.0)] title=MANCHESTER DERBY LEAGUE title_rect=[P: (136.0, 20.0), S: (160.0, 16.0)] caption_rect=[P: (971.0, 24.0), S: (133.0, 14.0)]
RESULTS mode=report rows=10 day=2026-08-15
CHROME issue-180-results-desktop vp=(1280.0, 720.0) back=[P: (24.0, 12.0), S: (96.0, 32.0)] continue=[P: (1116.0, 12.0), S: (140.0, 32.0)] title=RESULTS title_rect=[P: (136.0, 20.0), S: (49.0, 16.0)] caption=15/AUG/2026 caption_rect=[P: (1058.0, 24.0), S: (46.0, 14.0)]
CHROME issue-180-results-phone vp=(730.6667, 411.0) back=[P: (24.0, 12.0), S: (96.0, 32.0)] continue=[P: (566.6667, 12.0), S: (140.0, 32.0)] title=RESULTS title_rect=[P: (136.0, 20.0), S: (49.0, 16.0)] caption=15/AUG/2026 caption_rect=[P: (508.6667, 24.0), S: (46.0, 14.0)]
CHROME issue-180-hub-phone vp=(730.6667, 411.0) back=[P: (24.0, 12.0), S: (96.0, 32.0)] continue=[P: (566.6667, 12.0), S: (140.0, 32.0)] title=MANCHESTER DERBY LEAGUE title_rect=[P: (136.0, 20.0), S: (160.0, 16.0)] caption_rect=[P: (415.6667, 24.0), S: (139.0, 14.0)]
CHROME issue-180-hub-narrow vp=(426.6667, 240.0) back=[P: (24.0, 12.0), S: (96.0, 32.0)] continue=[P: (262.6667, 12.0), S: (140.0, 32.0)] title=MANCHESTER DER… title_rect=[P: (136.0, 20.0), S: (111.0, 16.0)]
```

Every title ends before the door starts (desktop 296 < 1116, handheld 296 <
566.7, narrow 247 < 262.7), and every caption ends 12 units left of it.

Tier-1 impacted suites (`gd-tools test --coverage …`, 15 mapped suites):

```text
Coverage: 57.2% lines, 55.3% branches
Total 247  Passed 247  Failed 0  Skipped 0  Duration 24.00s
Patch coverage vs base: 26/27 changed lines (96%), gate PASS (80% required)
```

E2E smoke:

```text
SMOKE OK MUN 1-3 MCI seed=1000 ticks=338637 wall=38.6s
```

## Notes

- `tests/test_league_sheets.gd` pins the RESULTS door (hub rect, pinned, BACK
  untouched, none on a single match report) and the title/caption clearance at
  1600×900, 913×411, 730×411 and 460×400.
- `tests/test_league_panel_ui.gd` drives the real scene: CONTINUE lands on
  RESULTS, RESULTS keeps the door, and pressing it settles the next day and
  shows the new results.
- Wiki: [UX — League season](ux/league-season) documents `CONTINUE` on RESULTS
  with the hub's meaning and the title band; [UX](ux) states that a header door
  never covers a title or caption. Placement across every sheet stays with #163.
