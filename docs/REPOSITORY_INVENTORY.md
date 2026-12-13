# Repository inventory

All six requested repositories were accessed and cloned into isolated local checkouts on 2026-12-13. Existing checkouts were not changed. GitHub authentication initially failed; owner reauthentication and added ZanySing access resolved it. Access identity belongs in the private access notes, not here.

| Repository | Inspected main HEAD | Role |
|---|---|---|
| [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) | `376454f58ec5` | Modern source, packaged releases, tests, manifest |
| [Platformer](https://github.com/mjcipriano/Platformer) | `f599010de45c` | Dots Adventure |
| [ZanyBattle](https://github.com/mjcipriano/ZanyBattle) | `35908902290a` | PlatformerExtreme arena game |
| [ZanySing](https://github.com/mjcipriano/ZanySing) | `d2811b914d5a` | Trackball-operated karaoke |
| [zanycade](https://github.com/mjcipriano/zanycade) | `8708c767f07f` | Cabinet documentation/config history; now documentation home |
| [ZanyBird](https://github.com/mjcipriano/ZanyBird) | `20ac1086577b` | Multiplayer flap game |

The public zanycade repository originally ended at 2021-11-28. A clean checkout at the same commit also exists on the Pi. That historical checkout lacks the actual live setLedByGame.py, end hook, modern LÖVE configuration and packages. The inspected lighting files and hooks are now preserved in this repository's lighting/ archive at Mike's request; unrelated raw backups remain private.

ZanyBird main is the initial baseline; dev is seven commits ahead with music, sound, powerups (shield, coin, heal), invincibility timing, ceiling, six-player join restriction and fireballs. Do not deploy main over an existing dev-derived export. No GitHub releases were listed.

ZanySing main is the initial baseline; dev is nine commits ahead with search/sorting/hover fixes, spectrum effects and microphone mute/selection. Its dev README describes OGV files, trackball navigation and Godot user-data Music storage. Deployed v0.8 includes MicSelectButton, MicSpectrum and Spectrum components absent from main, demonstrating dev-era features, but not an exact commit match. No GitHub releases were listed.

Platformer has a draft release containing DotsAdventure.zip; no published tagged release was established. ZanyBattle has no listed releases. Current source is newer than some installed filename versions, but exact build provenance is unresolved. See installed-game classifications rather than calling a package current from its filename alone.

28 owner repositories were visible to the authenticated account, fewer than the previously reported 43; this is an access-scoped inventory, not proof that other repositories disappeared. Additional relevant repository: **makecode-testfourplayer** (public). Its pxt.json names TestFourPlayer and targets MakeCode Arcade 1.4.41; the Pi has arcade-TestFourPlayer.elf and a MakeCode/McAirpos launcher. This establishes a strong filename/project connection, not a reproducible build match. Other installed MakeCode files: arcade-TestTwoPlayer.elf, Violet-MiniQuests1.elf, Coralyn-Flappy-bird.elf and Viole-Flappy-Bird.elf; their source provenance remains unresolved. **hide-fall** is a separate Godot 4 Quest/phone mixed-reality game per its README; **zany-ar** is empty at inspection. Keep both separate from the Pi cabinet work. pocket-arcade remains a separate browser project.

The old local game-agent workspace and src/zanygamedevbot directory are effectively empty of game source. Existing local Godot 3.4.5 and LÖVE tools remain usable. Do not confuse those locations with the newly created checkouts.
