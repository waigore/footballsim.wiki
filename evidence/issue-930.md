# Evidence — issue #930

- Issue: https://github.com/waigore/footballsim/issues/930
- Sub-issues: #931 catalogue, #932 systems seed, #933 matchday pick, #934 UX
- PRs: https://github.com/waigore/footballsim/pull/958 (merged as `e777080`), skills step https://github.com/waigore/footballsim/pull/956
- Platform(s) exercised: macOS arm64; Godot 4.7.2; pinned Alloy 6.2.0 on OpenJDK 21; ESPN authoring feed

## Expected

Every top-flight side kicks off in its manager's real preferred shape when the
squad supports it, absences can change the board according to propensity with
stubborn managers switching less, pre-match and club pages show preferred and
chosen, and a man given a shirt stands in that shirt on the briefing and at
kick-off. The catalogue is the closed twelve, the lower leagues are stable, and
the lineage of predicates `C-LINEUP-06..11` prove the new invariants.

## Proof

### Catalogue (#931)

`TeamData.FORMATIONS` is the twelve ordered-shirt shapes; `pl_snapshot verify`
fails when the seed table and `teams.gd` disagree. Tests:
`test_the_catalogue_holds_the_agreed_twelve_shapes`,
`test_every_shape_fills_from_one_squad_with_distinct_bodies`,
`test_the_label_table_maps_every_common_alias`.

```text
verify: OK   (23 competitions, 586 clubs, 12257 players, db_version 24)
```

### Systems seed (#932)

Preferred shapes come from the shape each side actually started in. A sample
from the rebuilt snapshot (`formation_samples` are the raw ESPN counts):

```text
ENG-MUN1 4-2-3-1   ENG-LIV1 4-2-3-1   ENG-ARS1 4-2-3-1
ESP-RMA1 4-1-4-1   ESP-BAR1 4-3-3     ESP-RSO1 4-4-2
GER-DOR1 3-4-2-1   GER-FCB1 4-2-3-1   GER-M051 3-5-2
ITA-INT1 3-5-2     ITA-ROMA1 3-4-2-1   ITA-JUV1 4-2-3-1
```

Overrides keep today's authored identities with a reason: AVL/NFO `4-4-2`, CRY
`3-5-2`, MCI `4-3-3`. Lower leagues draw a stable shape from the club id. Tests:
`test_top_flight_managers_do_not_all_share_one_shape`,
`test_the_lower_leagues_draw_a_stable_system`.

### Matchday pick (#933)

`StrongestXI.choose` keeps the preferred unless the second's shirt score clears
`clamp(4 + 16·stubborn − 4·reactive − 2·risk, 0, 24)`. Tests:
`test_the_bar_matches_the_agreed_reference_values`,
`test_a_stubborn_manager_keeps_his_shape_and_a_flexible_one_switches`,
`test_the_shirt_score_reads_overall_and_the_fill_is_stable`.

The Tier C model proves and catches all broken variants:

```text
alloy: model.als clean and satisfiable; 10 broken variant(s) caught
```

### UX (#934)

The briefing strip reads `PREFERRED 4-3-3 · TODAY 4-1-4-1 · 7TH · …`; the pitch
seats each man in his shirt; the club page row is `PREFERRED`; the manager page
shows `PREFERRED` and `TODAY`. Tests:
`test_the_briefing_carries_the_preferred_and_chosen_shape`,
`test_the_briefing_shape_is_the_shape_the_engine_fields`,
`test_the_club_page_shows_the_agreed_sections`.

```text
177 test(s) passed (pre-match, wiki model/screen/body, lineup, strongest XI, managers)
```

### Checks

```text
python tools/check_lineup_constraints.py --check --print-summary
11 predicates, 11 with tiers, 0 deferred, ...
tools/check_constraints_all.py --check
15 registries, 177 facts, 0 pending
python tools/pl_snapshot.py verify
verify: OK
```
