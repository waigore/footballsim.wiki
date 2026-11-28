# Evidence — issue #448 (UEFA list slice)

- Issue: https://github.com/waigore/footballsim/issues/448
- PR: https://github.com/waigore/footballsim/pull/543 (merged, UEFA slice)
- PR: https://github.com/waigore/footballsim/pull/563 (merged, domestic lists, homegrown, permits)
- Platforms exercised: desktop 1600×900 and phone pose 914×411 (touch), both
  captured in-engine by `tools/squad_list_shots.gd`
- Wiki SoT: [Registration and associations](registration) ·
  [UEFA club competitions](uefa)
- Design Record: [DR-20261128-38](dr-20261128-38)

## Expected

Registration is the eligibility layer, per competition. A continental entrant
carries a 25-slot list with four association-trained places and no non-EU cap,
frozen at window close; a stub entrant auto-registers its playable eleven. God
**force** skips consent, cash and FFP but never the list: an over-quota forced
signing still signs and reads `ineligible`, and the strongest eleven passes over
him ([DR-20261128-28](dr-20261128-28)).

## Proof

### The list on a real club's squad (desktop)

Manchester City, whose list is filled to its 25-slot cap. The block sits under
the squad and names the trained count and every player's state.

![Champions League list at 25 of 25](images/issue448-uefa-list.png)

### A forced signing past the cap reads ineligible (desktop)

One more adult forced into the squad: the list reads 26 / 25 and `PROVISIONAL`,
and the forced player reads `INELIGIBLE`.

![A forced signing past the cap reads ineligible](images/issue448-ineligible.png)

### The same block on a phone

![The UEFA list on the phone pose](images/issue448-uefa-list-phone.png)

### Logs

```text
LIST ENG-MCI1 used=25/25
SHOT issue448_uefa_list 1600x900
FORCED 5cc11055-9bf8-548d-aa1e-d2a7fcdde6d4 reads ineligible
SHOT issue448_ineligible 1600x900
SHOT issue448_uefa_list_phone 914x410
```

```text
tests/test_squad_list.gd — [OK] All 9 test(s) passed
  test_the_seed_registers_every_uefa_entrant
  test_a_real_club_reads_a_twenty_five_slot_list
  test_an_under_21_player_takes_no_slot
  test_the_twenty_sixth_signing_refuses_with_list_full
  test_force_never_skips_the_list
  test_a_refused_registration_also_refuses_the_uefa_row
  test_the_club_page_shows_the_uefa_list
  test_a_domestic_club_without_europe_shows_no_uefa_list
  test_the_engine_refuses_an_empty_list_call
```

## Notes

This is L9's UEFA slice: the 25-slot cap, the under-21 exemption, the
association-trained count, the refusal code and the force floor, plus the club
page block. The same code closes #481's fourth acceptance item — a real club's
SQUAD showing a UEFA list that blocks an over-quota force.

## Domestic lists, homegrown and permits (the rest of #448)

- Design Record: [DR-20261128-42](dr-20261128-42).
- Code: `market_eligibility.gd` (the counts), `market_registration.gd` (the rows,
  the season-one bootstrap, the permit layer and the window freeze),
  `MarketDealRules.list_check` (the domestic gate after the UEFA lists),
  `MarketDealCommit._write_registration` (the domestic row and its permit),
  `StrongestXI` (drops `ineligible`), `wiki_registration.gd`/`wiki_team.gd` (the
  club page block and LIST flag).

Season one grandfathers the shipped seed (`registered` or `provisional`); the
quota binds only on new signings, so no club is blocked from playing.

```text
$ gd-tools test tests/test_market_registration.gd
[OK] All 14 test(s) passed.
```

Covers season-one legality, the `list_full` refusal, the homegrown floor, the
permit that leaves a man ineligible and the XI filter, the U21 exemption, the
UCL declaration, the Italy 4+8 rule, the window freeze, cup-tied staying off, the
deal engine writing a registration, and the club page's REGISTRATION block and
LIST flag.

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- register --competition PL --inject permit
register: inject 'permit' -> {"code":"ok","state":"ineligible"}
market_sim register: {"injected":"permit",...,"ok":true}
```

Squad LIST flag on the club page (d. Luna reads INELIGIBLE):

![registration squad desktop](images/issue-448-registration-squad-desktop.png)

The REGISTRATION block: state, slots, homegrown, association:

![registration block desktop](images/issue-448-registration-block-desktop.png)

Phone pose:

![registration squad phone](images/issue-448-registration-squad-phone.png)
