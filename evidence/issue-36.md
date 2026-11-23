# Evidence — issue #36

- Issue: https://github.com/waigore/footballsim/issues/36 (container)
- Sub-issues: [#37](https://github.com/waigore/footballsim/issues/37) menu + navigation,
  [#38](https://github.com/waigore/footballsim/issues/38) settings + BGM,
  [#41](https://github.com/waigore/footballsim/issues/41) restyle + stills + rename,
  [#43](https://github.com/waigore/footballsim/issues/43) wiki UX follow-up
- PR: https://github.com/waigore/footballsim/pull/51
- Platform(s) exercised: macOS desktop (Godot 4.7.2); Android emulator
  (Pixel-class API 36, 2400×1080 landscape, debug APK); and the desktop phone
  overlay (`--ui-scale=2.19`, design viewport 730×411) plus headless layout
  tests at 913×411, 1000×450, 800×360 and 640×300.

## Expected

Cold start opens a main menu (Start Sim → fixture setup with Back to menu;
Settings with a persisted menu-music volume; Quit with confirm). The match HUD
returns to the menu and `Esc` confirms before quitting. A ~3-minute techno loop
plays on menu/settings only, never under the match, and crowd SFX are untouched.
Menu, settings, fixture picker and HUD share one modern-broadcast look with 4–6
generic stills behind the menu, and the player-facing product is **Football Sim**.

## Proof

| Screen | Desktop | Phone overlay | Android |
|--------|---------|---------------|---------|
| Main menu (stills + Ken Burns/crossfade) | [menu](images/issue-36-menu-desktop.jpg) | [menu](images/issue-36-menu-phone.jpg) | [menu](images/issue-36-android-menu.jpg) |
| Settings (volume only) | [settings](images/issue-36-settings.jpg) | — | [settings](images/issue-36-android-settings.jpg) |
| Fixture setup opened from the menu (`‹ MENU` back) | [fixture](images/issue-36-fixture-menu-back.jpg) | — | [fixture](images/issue-36-android-fixture.jpg) |
| Quit confirm (red QUIT / CANCEL) | [quit](images/issue-36-quit-confirm.jpg) | — | — |
| Match HUD with `MENU` door | [HUD](images/issue-36-hud-desktop.jpg) | [HUD](images/issue-36-hud-phone.jpg) | [kick-off](images/issue-36-android-hud.jpg) |
| HUD `MENU` → menu with `RESUME MATCH` | — | — | [menu](images/issue-36-android-menu-resume.jpg) |

- Desktop bar carries eight doors (pause, speed, mode, skip, camera, league,
  restart, menu); the phone bar carries nine (adds teams) and wraps rather than
  shrinking a door below 44 design units.
- `Esc` on the match raises the confirm; cancel returns to the paused match.
  Mid-match Change Teams still restarts on confirm and cancels back to the match.
- Settings writes `bgm_volume` to `user://prefs.cfg`; `0%` mutes; the launcher's
  `--clear-cache` wipes the userdata folder (now `Football Sim`).
- Menu music is `audio/menu_theme.ogg` (ElevenLabs Music, instrumental, 2:40,
  tail blended into the head for a seamless loop). It starts on the menu and
  settings, keeps playing through fixture setup, and stops at kick-off.
- On the Android emulator the full path was driven by taps: menu → Settings
  (volume 70 %) → Back → Start Sim → fixture sheet → KICK OFF → HUD, then the
  HUD `MENU` door → menu with `RESUME MATCH` → back into the live match.
- Five stills under `assets/menu/` (stadium, duel, keeper, trophy, celebration)
  are generic AI renders: no crests, sponsor text or real likenesses.
- Gates: [issue-36-gates.txt](logs/issue-36-gates.txt) — arch-lint OK, docs-lint
  OK, impact map complete, 256/256 tests, patch coverage 90%.

## Notes

- The product rename changes the Godot userdata folder, so an existing install's
  prefs start at the default level once; the launcher path was updated with it.
- Wiki UX pages updated in the same change: [ux](../ux), [main menu](../ux/main-menu),
  [settings](../ux/settings), [match screen](../ux/match-screen).
