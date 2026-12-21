# Evidence — issue #1911

- Issue: https://github.com/waigore/footballsim/issues/1911
- Parent: https://github.com/waigore/footballsim/issues/1907
- PRs: [#2215](https://github.com/waigore/footballsim/pull/2215) (merged), [#2225](https://github.com/waigore/footballsim/pull/2225)
- Platform(s) exercised: headless gd-tools suites and live Godot desktop captures (Linux, 1600×900, xvfb). Mobile uses the shared container layouts; it was not run on hardware.

## Expected

Norway reads clearly in the UI:

- The league drawer chips and the encyclopedia name ELS, OBO and NMC.
- The rules page explains the NFF tiebreak order, the calendar-year season, the OBOS-ligaen step ladder and where the UEFA places come from.
- Norwegian pages show the calendar-year season label, including in the encyclopedia with no save open and on the season-complete podium.
- Norway appears on the wizard, league tables, domestic cups and Transfer Hub.
- Registration shows the max-9 non-local cap instead of the homegrown rows.

## Proof

- **Codes and names:** the narrow drawer chips read NOR, NOR2 and NMC. The encyclopedia names are ELITESERIEN, OBOS-LIGAEN and NM CUPEN.
- **Rules notes:**
  - `NFF · GOAL DIFFERENCE AND GOALS FOR BEFORE HEAD-TO-HEAD`
  - `CALENDAR-YEAR SEASON · MARCH TO NOVEMBER · ROLLS IN DECEMBER`
  - `OBOS-LIGAEN · 3RD–6TH STEP LADDER (5V6 → 4TH → 3RD) · WINNER MEETS ELITESERIEN 14TH OVER TWO LEGS`
  - The play-off entry reads `ROUND 1`.
- **UEFA source note:** `SOURCE · ELS 2026 FINAL TABLE + NMC 2026-27 WINNER`. The year is the live Eliteserien once it is running, otherwise the last finished one.
- **Season label:** Norwegian league pages and the encyclopedia show the four-digit calendar-year label (`ELITESERIEN · 2026`, `OBOS-LIGAEN · 2026`). With no save bound, the encyclopedia reads the year from the competition rules instead of showing `2026-27`. The season state and podium header also read the calendar-year label for the Norway cycle (PR #2225).
- **Table RULES target:** pressing RULES on the OBOS-ligaen table tab opens OBOS-ligaen rules, not Eliteserien (PR #2225; the door now reads `screen.sheets.book.table.league_tab`).
- **Registration:** a `NON-LOCAL n / MAX 9` row replaces the HOMEGROWN and ASSOCIATION rows. A blocked list reads `TOO MANY NON-LOCALLY-TRAINED PLAYERS FOR THE LIST`.
- **Cups:** only NM CUPEN appears (64-club single-leg bracket from round one, neutral Ullevaal Stadion final); there is no Super Cup card.
- **Transfer Hub:** the WINDOWS list includes the NORWAY row.
- **Tests:** `tests/test_norway_ux.gd` (6 tests, including no-save encyclopedia year and podium label) and `tests/test_league_rules_ui.gd` (12 tests, including the table-tab RULES target) pass; 10 impacted tier-1 suites pass; `arch-lint`, docs-lint, no-comments-lint and the PR size estimate pass.

## Screenshots (live Norwegian save, 1600×900)

### New League wizard — Norway floor, ELITESERIEN / OBOS-LIGAEN cascade and CUPS toggle

![wizard](images/issue1911-wizard.png)

### League hub — Eliteserien and OBOS-ligaen fixtures (12 Sep 2026)

![hub](images/issue1911-hub.png)

### Eliteserien table — NOR tab, UCL/UEL/UECL/BARRAGE/RELEGATION bands

![Eliteserien table](images/issue1911-table_els.png)

### OBOS-ligaen table — NOR2 tab, UP/PLO/RELEGATION bands

![OBOS-ligaen table](images/issue1911-table_obo.png)

### Eliteserien rules — NFF order, calendar-year season and cross-cycle UEFA source

![Eliteserien rules](images/issue1911-rules_els.png)

### OBOS-ligaen rules — step ladder and promotion play-off round 1

![OBOS-ligaen rules](images/issue1911-rules_obo.png)

### Domestic Cups — NM Cupen only, no Super Cup

![Domestic cups](images/issue1911-cups.png)

### NM Cupen rounds and neutral Ullevaal Stadion final

![NM Cupen](images/issue1911-cup.png)

### NM Cupen bracket — 64-club first round through the semi-finals

![NM Cupen bracket](images/issue1911-cup_bracket.png)

### Transfer Hub — NORWAY window row

![Transfer Hub](images/issue1911-transfers.png)

### Club registration — NON-LOCAL 0 / MAX 9 and SLOTS 20 / 25

![Registration](images/issue1911-registration.png)

### Encyclopedia — Eliteserien calendar-year label

![Encyclopedia Eliteserien](images/issue1911-encyclopedia_els.png)

### Encyclopedia — OBOS-ligaen calendar-year label

![Encyclopedia OBOS-ligaen](images/issue1911-encyclopedia_obo.png)
