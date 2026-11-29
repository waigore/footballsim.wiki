# Evidence — issue #539

- Issue: https://github.com/waigore/footballsim/issues/539
- PRs: pending (`feat/squad-list-quota-539`)
- Platform(s) exercised: macOS arm64 (desktop 1600x900) and a phone pose (913x411 scaled 2x)

## Expected

From the issue:

- The under-21 slot count freezes at each window submission; a player who turns
  21 mid-season keeps the free slot until the next submission.
- A club whose exemptions lapsed opens the next season `provisional`, which
  blocks new registrations with `list_full` only and keeps selection and play.
- A club repairs by leaving a registered player off its list; he reads `unlisted`
  (employed, unselectable) and the slot frees.
- Youth intake never drops a boy.
- The squad block shows slots, ceiling and a projection when the next submission
  would go over; an over-ceiling club reads `PROVISIONAL`; a player left off the
  list reads `UNLISTED`.

## Proof

### Projection while still legal

The list is at 25 / 25 and reads `REGISTERED`. One exempt boy turns 21 before the
next winter submission, so the block adds the projection line
`NEXT LIST 1/JAN/2027 · 26 / 25 · 1 EXEMPT TURN 21`.

![Arsenal squad list at 25/25 with the projection line](images/issue539_projection_desktop.png)

### Over the ceiling reads PROVISIONAL

After the winter submission the lapsed exemption takes a slot: 26 / 25 and the
state reads `PROVISIONAL`. The squad table still shows every player `REGISTERED`
— provisional blocks new signings, not play.

![Arsenal squad list at 26/25 reading PROVISIONAL](images/issue539_provisional_desktop.png)

Phone pose of the same surface:

![Provisional list on a phone pose](images/issue539_provisional_phone.png)

### The UNLIST repair door

A player on the provisional club's page offers `UNLIST`, which leaves him off the
list to repair the quota.

![The UNLIST repair door on a provisional club's player page](images/issue539_repair_door_desktop.png)

### After the repair

Leaving him off the list brings the list back to 25 / 25 `REGISTERED`, and his row
now reads `UNLISTED`. His contract is untouched: he is still `CONTRACTED`. The XI
filter passes over him like any `ineligible` player.

![The squad list back at 25/25 REGISTERED with the player's row reading UNLISTED](images/issue539_unlisted_desktop.png)

Phone pose of the same surface:

![Unlisted row on a phone pose](images/issue539_unlisted_phone.png)

### Logs

```text
BEFORE ENG-ARS1 state=registered used=25
       projection={"date":"2026-09-01","lapses":0,"next_used":25,"over":0,"slots":25}
STATE  ENG-ARS1 = provisional used=26
AFTER UNLIST 0000028f-5f88-5778-8063-9925e4818c28 = unlisted state=registered
```

The changed-line coverage gate passes at 82% (threshold 80%) and the impacted
suite runs 377 tests green, including the new `tests/test_squad_quota.gd`.

## Notes

- The projection prints only when a submission is pending and would take the list
  over; at the winter close the lapsed exemption is already counted, so the
  projection clears and the state shows `PROVISIONAL`.
- Screens captured with `tools/squad_quota_shots.gd` at
  `--design=1600x900 --scale=1 --touch=0` and `--design=913x411 --scale=2 --touch=1`.
- Wiki pages updated with this issue: Registration and associations, Youth intake,
  Multi-season, UX — Transfer hub, plus [DR-20261129-02](../dr-20261129-02).
