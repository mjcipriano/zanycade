# Installed games

For the complete library across arcade and console systems, see the [public game inventory](../inventory/README.md). This page details custom-game packages and source/version relationships.

Verified live 2026-12-13. All 15 top-level custom packages were hashed on the Pi; full SHA-256 values follow. The older-version directory was listed but not fully copied or hashed. File dates are evidence of timestamps, not reliable build dates or source commits.

| Package | Bytes | SHA-256 | Classification |
|---|---:|---|---|
| DotsAdventure-v0.1.zip | 73212960 | `6fafa3bb452e862543218bb3ecf958367facfb9ee65969619fecae35bf007738` | Installed version; exact source commit unresolved |
| DotsAdventure-v0.2.zip | 73213084 | `fa94afec419c9885bcde835d0bb0fbfbabbe6017a3a06f87a6541bf35e1eca86` | Installed version; exact source commit unresolved |
| DotsAdventure-v0.3.zip | 73215214 | `403a5d8c7d820400c89c5debb4559f269c7cc6a80ada5037d3b5c124b9d7230a` | Installed version; exact source commit unresolved |
| ZanyBattle-v0.17.zip | 32099166 | `71f4e53ff1bcd852108e0670cd11278cc55bfa9fb1a99da7275d4c26f906f8c1` | Installed version; exact source commit unresolved |
| ZanyBattle-v0.18.zip | 32180596 | `4d49ed366ee815665042d98dd46be48a68ed5002a11bcf8e89a587721d068500` | Installed version; exact source commit unresolved |
| ZanyBattle-v0.19.zip | 32180739 | `5ceeff75742a79e0fbc6a5c71420b41b04279b175c9b5257f4130d65b876cc1b` | Installed version; exact source commit unresolved |
| ZanyBird-v0.0.10.zip | 8157376 | `8f4a2cb1f9a74af28e582755290543bec9af6c23690de44a120a18a78bd30683` | Installed version; exact source commit unresolved |
| ZanyBird-v0.0.11.zip | 8159040 | `546193443966518b2d04693ab46e376369b9de873bb20d52ec7ca9c7ddd6afc3` | Installed version; exact source commit unresolved |
| ZanySing-v0.8.zip | 87351 | `1a449f0c061c7e66e713defafe09e312f27d194e638539d7984336650ad3e9ce` | Dev-era features; exact source commit unresolved |
| wardens-of-the-core.zip | 35377 | `faab476363f136126c4483bb62a7718710e8309c7285c9842e123c84389eb770` | Exact repository release match; source has later changes |
| cobalt-sweep.love | 805167 | `d155d7cd0941504a26ecffba04164d7ca8167ec676853551b711869a0ed3ed33` | Exact repository release and packaged Lua source match |
| love-audio-test.love | 787159 | `5eb7587eb1fec9e28ea04b55e2b8edebdd16b87387ff1392ef8fe37f168d2883` | Exact repository release and packaged Lua source match |
| love2d-test.love | 3340 | `d5789820d542458c1ba1b6990b6fc657f2d97acd17e59b85e7eec3195d1c932f` | No matching artifact in six repositories; embedded main.lua recovered |
| pocket-heist.love | 30854 | `a0c15b9277549ca4c2d13da9674c99cf49ddd4d0a7f8a7117b5b36f587ba9221` | Exact repository release and packaged Lua source match |
| wardens-of-the-core-love.love | 52719 | `2d5c2479bf6112200ac7fee6748df43ecd9f3f03c235e08049c67c6766ed0c38` | Exact repository release and packaged Lua source match |

## Confirmed drift and defects

All five modern game/diagnostic releases (Godot Wardens, Cobalt Sweep, LÖVE Wardens, Pocket Heist and LOVE Audio Test) match repository release files exactly. All packaged Lua files match corresponding current source, with no missing Lua files in the inspected packages.

**Godot Wardens is stale relative to source.** The ZIP has not changed since import commit 7dd0db4. Current source differs in Main.gd, GameRules.gd and balance_contract.gd: 411 additions and 49 deletions. These include rendering/performance and special-effects changes. A matching release hash does not mean matching current source. Rebuild and hardware-test in a later phase; do not overwrite the installed build now.

**LÖVE Wardens packaging documentation is incomplete.** GAME.md's zip command omits `config/`, while the source requires config/levels.lua. The existing deployed release does include that file. A fresh build using only the documented arguments could fail; updating an existing ZIP could mask the omission by retaining old entries. Future builds must start with a fresh archive and validate required files.

**Dots Adventure source progression defect confirmed.** end_goal.gd has two consecutive Level2 checks: the first loads Level1, making the later Level3 transition unreachable. Players.gd repeats the condition in two paths. The deployed export contains compiled .gdc scripts; the source defect's presence in the installed binary is unverified.

Cobalt Sweep diagnostics/audio test and Pocket Heist `POCKET_HEIST_CAPTURE` are present in deployed source. Pocket Heist's capture mode selects a deterministic scenario, saves a game screenshot and exits; it is a test-mode render, not passive capture of normal gameplay or a photograph of the monitor.

Highest filename versions present: Dots v0.3, Battle v0.19, Bird v0.0.11, Sing v0.8. Lower versions remain installed and may be selectable; retain them. Do not label the highest filename as the latest release without source/build evidence. love2d-test.love lacks repository provenance, but its Lua source is recoverable and privately backed up.

The Pi also contains a standalone DotsAdventure.pck in its home directory and many archived game versions. Complete local backup copies exist for the modern small packages, ZanySing v0.8 and custom scripts/configuration. The bulk asset archive is incomplete and is not a valid restore source.
