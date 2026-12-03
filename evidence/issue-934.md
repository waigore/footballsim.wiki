# Evidence — issue #934

- Issue: https://github.com/waigore/footballsim/issues/934
- PRs: https://github.com/waigore/footballsim/pull/987 (open); earlier surfaces https://github.com/waigore/footballsim/pull/958 (merged `e777080`)
- Platform(s) exercised: Linux x86_64; Godot 4.7.2; 1600x900 and 390x780 windows

## Expected

Pre-match shows the manager's preferred shape and, when the side has adapted,
today's chosen shape, staying legible on a narrow window; the club and manager
pages expose the preferred shape; the briefing shape is the shape the engine
kicks off in.

## Proof

### Wide briefing — preferred and today

Bristol City's manager prefers `4-1-4-1`; the matchday pick chose `4-4-2`, so the
strip reads the full line with the place and form:

```text
PREFERRED 4-1-4-1 · TODAY 4-4-2 · 20TH · L
```

![Wide briefing strip](images/issue-934-strip-wide.png)

Live catalogue capture of the briefing (`shots/ux_vlm/pre-match.png`):

![Pre-match catalogue capture](images/issue-934-ux-pre-match.png)

### Narrow briefing — the word drops, both shapes stay

At 390x780 the strip cannot hold the whole line, so it drops only the word
`PREFERRED` and keeps both shapes inside its own lane. The club name yields and
the abbreviation is no longer overprinted:

```text
4-1-4-1 · TODAY 4-4-2
```

![Narrow briefing strip](images/issue-934-strip-narrow.png)

### Manager page — preferred and today

The manager page reads the authored preferred shape under `PREFERRED` and adds
`TODAY 4-4-2` because the club row carries the chosen shape:

```text
PREFERRED  4-1-4-1
TODAY      4-4-2
```

![Manager page formation rows](images/issue-934-manager-page.png)

### Club page — preferred with no fixture context

The club page row is `PREFERRED 4-1-4-1`, never the chosen shape:

![Club page preferred row](images/issue-934-club-page.png)

Live catalogue capture of the encyclopedia (`shots/ux_vlm/encyclopedia.png`):

![Encyclopedia catalogue capture](images/issue-934-ux-encyclopedia.png)

### Tests

```text
test_ui_pre_match.test_the_strip_drops_preferred_on_a_narrow_window_and_keeps_both_shapes
test_ui_pre_match.test_a_wide_strip_names_the_preferred_shape_in_full
test_pre_match.test_a_narrow_strip_drops_the_word_preferred_and_keeps_both_shapes
test_pre_match.test_a_cup_briefing_reads_its_own_chosen_shape_not_the_league_row
test_wiki_model.test_the_manager_page_shows_the_preferred_shape_and_today_when_it_differs
334 test(s) passed (impacted suite) in 110 s
```

## Notes

Three review gaps from #958 are closed: the narrow strip no longer clips a shape,
the manager page no longer prints the chosen shape under `FORMATION`, and a
regression test pins the cup briefing to its own chosen shape.
