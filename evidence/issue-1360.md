# Evidence — issue #1360 (club Academy and youth intake hub UI)

- Issue: https://github.com/waigore/footballsim/issues/1360
- PRs: https://github.com/waigore/footballsim/pull/1438
- Platform(s) exercised: Linux desktop 1600×900, phone 914×411 (touch)

## Expected

An `ACADEMY · n YOUTH` hub directly below `SQUAD` for non-stub clubs: grades out
of 5, a youth table sorted by potential, rows opening the player, a touch-safe
`PROMOTE` action in the trailing cell, clear blocked labels, an empty state, and
omission for stub clubs.

## Proof

### Screenshots

Desktop, Arsenal academy with comfortable grades:

![academy desktop](images/issue-1360-academy-desktop-1600.png)

Phone:

![academy phone](images/issue-1360-academy-phone-914.png)

### Logs

```text
gd-tools test tests/test_academy_ui.gd
All tests passed.
```

`WikiBody.button_id` hit-tests the `ACTION` column at `TAP_ROW_H = 49` before row
navigation; confirming `PROMOTE` moves the player to `SQUAD` and is idempotent.

## Notes

The grades and youth rows read the persisted grades and the academy roster from
#1358; the `PROMOTE` door calls `AcademyPromotion.promote`.
