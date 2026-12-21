# Evidence — issue #1911

- Issue: https://github.com/waigore/footballsim/issues/1911
- Parent: https://github.com/waigore/footballsim/issues/1907
- PR: [#2215](https://github.com/waigore/footballsim/pull/2215) (merged)
- Platform(s) exercised: headless gd-tools (macOS), CI ux-vlm live captures (Linux, desktop)

## Expected

Norway reads clearly in the UI:

- The league drawer chips and the encyclopedia name ELS, OBO and NMC.
- The rules page explains the NFF tiebreak order, the calendar-year season, the OBOS-ligaen step ladder and where the UEFA places come from.
- Norwegian pages show the calendar-year season label.
- Registration shows the max-9 non-local cap instead of the homegrown rows.

## Proof

- **Codes and names:** the narrow drawer chips read NOR, NOR2 and NMC. The encyclopedia names are ELITESERIEN, OBOS-LIGAEN and NM CUPEN.
- **Rules notes:**
  - `NFF · GOAL DIFFERENCE AND GOALS FOR BEFORE HEAD-TO-HEAD`
  - `CALENDAR-YEAR SEASON · MARCH TO NOVEMBER · ROLLS IN DECEMBER`
  - `OBOS-LIGAEN · 3RD–6TH STEP LADDER (5V6 → 4TH → 3RD) · WINNER MEETS ELITESERIEN 14TH OVER TWO LEGS`
  - The play-off entry reads `ROUND 1`.
- **UEFA source note:** `SOURCE · ELS <year> FINAL TABLE + NMC <season> WINNER`. The year is the live Eliteserien once it is running, otherwise the last finished one.
- **Season label:** Norwegian league pages show the four-digit calendar-year label (for example 2027) and not the August–May label.
- **Registration:** a `NON-LOCAL n / MAX 9` row replaces the HOMEGROWN and ASSOCIATION rows. A blocked list reads `TOO MANY NON-LOCALLY-TRAINED PLAYERS FOR THE LIST`.
- **Tests:** new `tests/test_norway_ux.gd`. 17 impacted suites (363 tests) pass, and the drawer test counts all 74 competitions.

## Screenshots (CI ux-vlm live captures)

Encyclopedia grid, showing ELITESERIEN, OBOS-LIGAEN and NM CUPEN:

![encyclopedia](images/ux-norway-encyclopedia.png)

League hub:

![league hub](images/ux-norway-league-hub.png)
