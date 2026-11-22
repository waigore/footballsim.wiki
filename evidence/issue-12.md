# Evidence — issue #12

- Issue: https://github.com/waigore/footballsim/issues/12
- Parent: [#11](https://github.com/waigore/footballsim/issues/11) · full proof: [evidence/issue-11](issue-11)
- PRs: https://github.com/waigore/footballsim/pull/18 (merged)
- Platform(s): desktop + compact landscape (data/sim; no platform-specific UI)

## Expected

Every playable club resolves to its real manager plus an identity profile; profiles bias decisions (seeded); behaviour is playable on both platforms; the wiki documents the binding.

## Proof

`ManagerData.profile(club_id)` returns the club's real manager name from the squad shards plus: `reactive`, `stubborn`, `risk`, `patience`, `sub_style`, preferred `levers`, preferred `formation`/`mentality`, one-line `trait`.

- `test_every_club_has_its_real_manager_and_a_profile` — all 20 club ids: full profile, name equals squad data, traits in range, known formation/mentality, at least 8 distinct reactivity buckets.
- `test_reactive_profiles_change_more_than_stubborn_ones` — seeded synthetic timelines: a reactive/low-stubborn profile makes more changes than a stubborn/low-reactive one.
- Probe log lists the bound managers: `R. Amorim`, `P. Guardiola` — [`logs/issue-11-probe-managers.log`](logs/issue-11-probe-managers.log).

## Notes

Profiles are inputs to the decision engine only; they never apply pitch physics. Binding is complete for every club in `TeamData.team_ids()`.
