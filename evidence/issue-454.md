# Evidence — issue #454

- Issue: https://github.com/waigore/footballsim/issues/454
- PR: https://github.com/waigore/footballsim/pull/581 (open at capture)
- Platforms exercised: desktop 1600×900 and phone pose 1826×822 (913×411 at 2×),
  captured in-engine by `tools/market_history_shots.gd`
- Wiki SoT: [UX — Transfer hub](ux/transfer-hub) · [Transfers](transfers)
- Code: `scripts/ui/wiki_history.gd`, `wiki_player.gd`, `wiki_team.gd`,
  `market_registration.gd`; `tools/market_sim/move.gd`

## Expected

A mid-season mover keeps a stat line for both clubs under the per-club stat key.
The player page shows career and transfer history and the club page shows the
spell. The strongest XI and the match engine ignore `pending` and `ineligible`
players. The club squad and ledger reflect the move, and the encyclopedia reads
the registered club. No cup-tied rule applies, so a mover stays selectable. The
isolated run `market_sim move --midseason --clubs 20` keeps both clubs' lines
with no AI or news module loaded.

## Proof

### The player page: both clubs' season lines and the transfer spells (desktop)

B. Saka has moved from Arsenal to Aston Villa mid-season. CAREER BY CLUB keeps
an Arsenal line (18 apps, 7 goals, 3 assists) and an Aston Villa line (4 apps,
2 goals, 1 assist); TRANSFER HISTORY shows the Chelsea youth spell and the
Arsenal spell with its 20 Aug 2026 move and £5.0M fee.

![Player page with career by club and transfer history](images/issue-454-player-desktop.png)

### The same blocks on a phone

![Player page on the phone pose](images/issue-454-player-phone.png)

### The former club page shows the spell

![Arsenal page with the outgoing spell](images/issue-454-club-desktop.png)

![Former club page on the phone pose](images/issue-454-club-phone.png)

### Logs

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- \
    move --midseason --clubs 20
move: 4506cc67-8c8c-5e29-ae0d-f831c89857dc from ENG-ARS1 to ENG-AVL1 on 2026-08-20 (signed)
before: [{"apps":1,"club_id":"ENG-ARS1","competition_id":"PL","goals":0,"season_index":0}]
after:  [{"apps":1,"club_id":"ENG-ARS1","competition_id":"PL","goals":0,"season_index":0},
         {"apps":2,"club_id":"ENG-AVL1","competition_id":"PL","goals":0,"season_index":0}]
history: [{"club_id":"ENG-ARS1","from_date":"2026-08-15","to_date":"2026-08-20"}]
market_sim move: {"clubs":["ENG-ARS1","ENG-AVL1"],"from":"ENG-ARS1",
  "moved":"ENG-AVL1","ok":true, "lines":[...], "history":[...]}
```

```text
$ gd-tools test tests/test_market_move.gd
Test Results
 Total  Passed  Failed  Skipped  Duration
     8       8       0        0     0.49s
[OK] All 8 test(s) passed.
  test_a_midseason_mover_keeps_a_line_for_both_clubs
  test_the_player_page_shows_career_by_club_and_transfer_history
  test_the_club_page_shows_the_spell
  test_the_club_squad_reflects_the_move
  test_the_player_page_reads_his_registered_club
  test_pending_and_ineligible_players_are_not_picked
  test_a_moved_player_is_still_selectable
  test_the_move_verb_keeps_both_clubs_lines
```

```text
$ gd-tools test tests/test_market_registration.gd tests/test_market_ui.gd \
    tests/test_wiki_model.gd tests/test_wiki_render.gd tests/test_market_move.gd
[OK] All 66 test(s) passed.
```

```text
$ gd-tools test <impacted suites: 19 files>
[OK] All 319 test(s) passed.
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (94% vs 80% required)
```

## Notes

Stat attribution is the existing per-club key
`(player_id, competition_id, club_id)` written by the report ledger; the PR adds
the read paths and keeps `pending` registrations out of selection alongside
`ineligible`. Cup-tied stays off, so a mover is still selectable. The wiki
follow-up is in place: [UX — Transfer hub](ux/transfer-hub) describes each spell
with club, dates and fee and both clubs' season lines for a mid-season mover, and
[Transfers](transfers) states the per-club stat key and the re-homed absence.
