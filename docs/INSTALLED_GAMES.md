# Installed games

For the complete library across arcade and console systems, see the [public game inventory](../inventory/README.md). This page details custom-game packages and source/version relationships.

Verified live 2026-12-13; the current LÖVE games 2027-01-01, Dots Adventure v0.4 2026-12-28. All 15 earlier top-level custom packages were hashed on the Pi; full SHA-256 values follow. The older-version directory was listed but not fully copied or hashed. File dates are evidence of timestamps, not reliable build dates or source commits.

| Package | Bytes | SHA-256 | Classification |
|---|---:|---|---|
| DotsAdventure-v0.1.zip | 73212960 | `6fafa3bb452e862543218bb3ecf958367facfb9ee65969619fecae35bf007738` | Installed version; exact source commit unresolved |
| DotsAdventure-v0.2.zip | 73213084 | `fa94afec419c9885bcde835d0bb0fbfbabbe6017a3a06f87a6541bf35e1eca86` | Installed version; exact source commit unresolved |
| DotsAdventure-v0.3.zip | 73215214 | `403a5d8c7d820400c89c5debb4559f269c7cc6a80ada5037d3b5c124b9d7230a` | Installed version; exact source commit unresolved |
| DotsAdventure-v0.4.zip | 73214534 | `82b2f01091ce174fd6acf96a11f4553317d0f7a5cbb7ad020346beef7b7dcc20` | Package of v0.3 with the three changed scripts of tag v0.4 in Platformer, installed 2026-12-28 |
| ZanyBattle-v0.17.zip | 32099166 | `71f4e53ff1bcd852108e0670cd11278cc55bfa9fb1a99da7275d4c26f906f8c1` | Installed version; exact source commit unresolved |
| ZanyBattle-v0.18.zip | 32180596 | `4d49ed366ee815665042d98dd46be48a68ed5002a11bcf8e89a587721d068500` | Installed version; exact source commit unresolved |
| ZanyBattle-v0.19.zip | 32180739 | `5ceeff75742a79e0fbc6a5c71420b41b04279b175c9b5257f4130d65b876cc1b` | Installed version; exact source commit unresolved |
| ZanyBird-v0.0.10.zip | 8157376 | `8f4a2cb1f9a74af28e582755290543bec9af6c23690de44a120a18a78bd30683` | Installed version; exact source commit unresolved |
| ZanyBird-v0.0.11.zip | 8159040 | `546193443966518b2d04693ab46e376369b9de873bb20d52ec7ca9c7ddd6afc3` | Installed version; exact source commit unresolved |
| ZanySing-v0.8.zip | 87351 | `1a449f0c061c7e66e713defafe09e312f27d194e638539d7984336650ad3e9ce` | Dev-era features; exact source commit unresolved |
| wardens-of-the-core.zip | 35377 | `faab476363f136126c4483bb62a7718710e8309c7285c9842e123c84389eb770` | Exact repository release match; source has later changes |
| battle-at-zany-gate.love | 19007728 | `e1b63dba52b7541939d4338332776fe4b362c9d698b514e867d0301b55f9793d` | Release battle-at-zany-gate/v1.7.0 in arcade-game-pack, installed 2027-01-01 |
| cobalt-sweep.love | 17711415 | `4d3f960a8c8accd67b52ee9cb9a9c8a0d24ba73f83e933bd1c7ba7d2aa9de2b2` | Release cobalt-sweep/v2.4.0 in arcade-game-pack, installed 2027-01-01 |
| love-audio-test.love | 787159 | `5eb7587eb1fec9e28ea04b55e2b8edebdd16b87387ff1392ef8fe37f168d2883` | Exact repository release and packaged Lua source match |
| love2d-test.love | 3340 | `d5789820d542458c1ba1b6990b6fc657f2d97acd17e59b85e7eec3195d1c932f` | No matching artifact in six repositories; embedded main.lua recovered |
| pocket-heist.love | 13455124 | `91239aedfd3df068e5e0b785677ef6644de48aace78c9e01370b4d0c1331e2e3` | Release pocket-heist/v1.5.0 in arcade-game-pack, installed 2027-01-01 |
| wardens-of-the-core-love.love | 19148266 | `2de608b8e49354480311f2e3476e63d647fb7741fd9a9d38262848bf6472dff0` | Release wardens-of-the-core-love/v1.6.0 in arcade-game-pack, installed 2027-01-01 |
| zany-jukebox.love | 25763726 | `30ebab7d398a930f7ca88c4361225c0af90ef4cb97976253c849e83e3245e431` | Release zany-jukebox/v1.2.0 in arcade-game-pack, installed 2027-01-01 |
| zany-party.love | 29879140 | `fa94a07de46236fa90993098295222cfe1bf72c2111e63c480312bcbaee1f6da` | Release zany-party/v1.2.0 in arcade-game-pack, installed 2027-01-01 |
| zany-sing.love | 12887817 | `660e3b935e29629976678c7294361d1d702380ee41dfe721398f2751762b327b` | Release zany-sing/v1.2.0 in arcade-game-pack, installed 2027-01-01 |

## Confirmed drift and defects

The seven current LÖVE games (Cobalt Sweep, Pocket Heist, Wardens of the Core, The Battle at Zany Gate, Zany Party, Zany Sing, Zany Jukebox), Godot Wardens and LOVE Audio Test match repository release files exactly. The versions installed before 2026-12-25 are kept on the cabinet in `~/.local/share/zanycade/love-backups/`; copying one back over the file in `~/RetroPie/roms/love/` restores it.

**Godot Wardens is stale relative to source.** The ZIP has not changed since import commit 7dd0db4. Current source differs in Main.gd, GameRules.gd and balance_contract.gd: 411 additions and 49 deletions. These include rendering/performance and special-effects changes. A matching release hash does not mean matching current source. Rebuild and hardware-test in a later phase; do not overwrite the installed build now.

**Packaging a LÖVE game.** Zip the contents of the game's `source/` folder into a fresh archive with `main.lua` at its root. Updating an old archive can hide a missing folder.

**Dots Adventure: use v0.4.** Up to v0.3 the goal of Level 2 leads back to Level 1, so Levels 3 and 4 cannot be reached. In v0.4 the levels follow one another as 1, 2, 3, 4, 1. Level 4 is a sketch: a short floor with coins and snails.

**LED panel.** The seven LÖVE games tell the [LED panel](../panel/README.md) above the screen what goes on. They never wait for it.

**Family sign-in.** The LÖVE games share a sign-in of three letters and a PIN of four buttons, with levels, trophies and a goal of the week. Every game keeps its own complete copy (`family-a.sav`, `family-b.sav` in its folder under `~/.local/share/love/`) and reads the others when it starts, so no game needs another one. A forgotten PIN: put a file `reset-pin.txt` with the three letters into the folder of any of these games and start it.

The rebuilt LÖVE games have test hooks that do nothing unless a `ZC_...` environment variable is set: computer players, fixed scenes, seeds and a frame rate log. Each game's GAME.md lists them.

Highest filename versions present: Dots v0.4, Battle v0.19, Bird v0.0.11, Sing v0.8. Lower versions remain installed and may be selectable; retain them. Do not label the highest filename as the latest release without source/build evidence. love2d-test.love lacks repository provenance, but its Lua source is recoverable and privately backed up.

The Pi also contains a standalone DotsAdventure.pck in its home directory and many archived game versions. Complete local backup copies exist for the modern small packages, ZanySing v0.8 and custom scripts/configuration. The bulk asset archive is incomplete and is not a valid restore source.
