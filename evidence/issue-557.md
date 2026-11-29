# Evidence — issue #557

- Issue: https://github.com/waigore/footballsim/issues/557
- PRs: (opening)
- Platform(s) exercised: macOS arm64 render at the 411x914 dp and 640x360 dp handset design spaces, and the desktop 1600x900 sheet

## Expected
The picker states what the club count counts on a phone-sized screen, so a cut
line still reads `234 CLUBS · …` and never `234 PREMIER LEAGUE …`.

## Proof
### Screenshots
![411 dp: the caption leads with 234 CLUBS and ends with an ellipsis](images/ux20261129-issue557-picker-411.png)

![640x360 dp: the same line, still leading with 234 CLUBS](images/ux20261129-issue557-picker-360.png)

![1600x900: the whole line fits, count and unit first](images/ux20261129-issue557-picker-1600.png)

### Logs
```text
411 dp: 234 CLUBS · PREMIER LEAGUE + CHAMPIONSHIP + LEAGUE ONE + LEAGUE TWO + NATIONAL LEAGUE + LA LIGA + BU…
360 dp: 234 CLUBS · PREMIER LEAGUE + CHAMPIONSHIP + LEAGUE ONE + LEAGUE TWO + NATION…
gd-tools test tests/test_pre_match.gd: 37 passed
gd-tools test (16 impacted suites): 298 passed
```

## Notes
- `TeamSelect.clubs_line` now formats `"<count> CLUBS · <competition list>"`, so
  the fitted line keeps the count and its unit instead of trailing `CLUBS` after
  a list that never fits on a phone.
- The desktop sheet still prints the whole sentence; the count and unit simply
  lead it now.
- Regression test: `test_a_phone_picker_caption_keeps_the_unit_when_it_is_cut`
  fits the real `ALL` line at 914x411 and 640x360 and asserts it begins with
  `234 CLUBS` and stays inside its lane.
