# Emulator choices changed

These arcade games were set to an emulator that could not start them. On December 24, 2026 each was moved to an installed emulator that knows the game and whose expected ROM files all match the installed set by checksum. All of them start; [test results](GAME_START_TESTS.md) include the few that run slowly.

| Game | Entry | Before | Now |
|---|---|---|---|
| Aero Fighters 2 | `arcade/sonicwi2.zip` | `lr-mame2003` | `lr-fbneo` |
| Arch Rivals (rev 4.0 6/29/89) | `arcade/archrivl.zip` | `advmame-0.94` | `lr-mame2003` |
| Bubble Bobble (bootleg, set 2) | `arcade/sboblbobla.zip` | system default (`lr-mame2003`) | `lr-fbneo` |
| Combat School | `arcade/combatsct.zip` | system default (`lr-mame2003`) | `lr-mame2010` |
| Crime Fighters 2 (Asia, 2 Players, ver. U) | `arcade/vendetta2pu.zip` | system default (`lr-mame2003`) | `lr-fbneo` |
| Ms. Pac-Man (speedup hack) | `arcade/mspacmnf.zip` | system default (`lr-mame2003`) | `lr-fbneo` |
| Omega Race (set 1) | `arcade/omegrace.zip` | `advmame-0.94` | `lr-mame2003` |
| Robocop 2 (Japan v0.11) | `arcade/robocop2j.zip` | system default (`lr-mame2003`) | `lr-fbneo` |
| Segasonic The Hedgehog (Japan, rev. C) | `arcade/sonic.zip` | `advmame-0.94` | `lr-fbneo` |
| Space Duel (version 2) | `arcade/spacduel.zip` | `advmame-0.94` | `lr-mame2003` |
| Spy Hunter II (rev 2) | `arcade/spyhunt2.zip` | `advmame-0.94` | `lr-mame2003` |
| Star Wars (set 1) | `arcade/starwars.zip` | `advmame-0.94` | `lr-mame2003` |
| Sunset Riders (2 Players ver UBC) | `arcade/ssridersubc.zip` | system default (`lr-mame2003`) | `lr-fbneo` |
| SVC Chaos - SNK Vs. Capcom (bootleg) | `arcade/svcsplus.zip` | system default (`lr-mame2003`) | `lr-fbneo` |
| Tecmo World Cup '90 (World) | `arcade/wc90.zip` | `lr-fbneo` | `lr-mame2003` |
| The Empire Strikes Back | `arcade/esb.zip` | `advmame-0.94` | `lr-mame2003` |
| The King of Fighters 2002 (The King of Fighters 2002 bootleg) | `arcade/kf2k5uni.zip` | system default (`lr-mame2003`) | `lr-fbneo` |
| Title Fight (World) | `arcade/titlef.zip` | `advmame-0.94` | `lr-mame2003-plus` |
| Undercover Cops | `arcade/uccopsar.zip` | system default (`lr-mame2003`) | `lr-fbneo` |
| Vindicators (rev 5) | `arcade/vindictr.zip` | `advmame-0.94` | `lr-mame2003` |
| Vindicators Part II (rev 3) | `arcade/vindctr2.zip` | `advmame-0.94` | `lr-mame2003` |
| Zektor (Revision B) | `arcade/zektor.zip` | `advmame-0.94` | `lr-mame2003` |

Ten more were changed the same day, when [system files were added beside the games](GAME_START_TESTS.md#system-files-added-beside-the-games):

| Game | Entry | Before | Now |
|---|---|---|---|
| Tecmo World Soccer '96 | `arcade/tws96.zip` | `lr-fbneo` | `lr-mame2010` |
| Baku Baku Animal | `arcade/bakubaku.zip` | `lr-fbneo` | `lr-mame2003` |
| Astra SuperStars | `arcade/astrass.zip` | `lr-mame2010` | `lr-mame2003` |
| Critter Crusher | `arcade/critcrsh.zip` | `lr-mame2010` | `lr-mame2003` |
| Groove on Fight | `arcade/groovef.zip` | `lr-mame2010` | `lr-mame2003` |
| Guardian Force | `arcade/grdforce.zip` | `lr-mame2010` | `lr-mame2003` |
| Pebble Beach | `arcade/pblbeach.zip` | `lr-mame2010` | `lr-mame2003` |
| Princess Clara Daisakusen | `arcade/prikura.zip` | `lr-mame2010` | `lr-mame2003` |
| Soukyugurentai / Terra Diver | `arcade/sokyugrt.zip` | `lr-mame2010` | `lr-mame2003` |
| Steep Slope Sliders | `arcade/sss.zip` | `lr-mame2010` | `lr-mame2003` |

MAME 2003 does not know Critter Crusher, so that game returns to the menu at once. In MAME 2010 it would stall on a frozen screen.

`advmame-0.94` was selected for eleven of them, but that version is not installed.

- **Title Fight** uses MAME 2003-Plus because it connects the neighbouring joystick as the second fist. FBNeo leaves the second stick unconnected.
- **SegaSonic The Hedgehog** uses FBNeo, which lists it as working; the MAME versions here list it as preliminary. FBNeo reads the joystick, not the trackball.
- **Aero Fighters 2** was set to MAME 2003, which looks for the Neo Geo BIOS beside the game and does not find it. FBNeo reads it from the BIOS folder.

## Still not starting

| Game | Needs |
|---|---|
| Tecmo World Soccer '96 in the Neo Geo menu | The Neo Geo folder has no system file for MAME 2010. Use the entry in the Arcade menu |
| Critter Crusher | No installed emulator runs it |
| Rumba Lumber | `a23_11.bin`, missing from the installed ROM |

The original settings are in `~/.local/share/zanycade/emulator-backups/` on the cabinet. To undo one game, choose its emulator from the runcommand menu while it loads.
