# Emulator choices changed

These arcade games were set to an emulator that could not start them. On December 24, 2026 each was moved to an installed emulator that knows the game and whose expected ROM files all match the installed set by checksum. All of them start; [game speed](GAME_SPEED.md) lists the ones that run slowly.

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

After every game in the library was started on the cabinet, nineteen more were moved. Each was then launched on the cabinet screen from its saved setting and reached its title screen or play.

| Game | Entry | Before | Now | Reason |
|---|---|---|---|---|
| Atomic Point (Korea) | `arcade/atomicp.zip` | `lr-fbneo` | `lr-mame2010` | Picture was garbled |
| Bomberman 64 (USA) | `n64/Bomberman 64 (USA).z64` | system default (`mupen64plus-auto`) | `mupen64plus-gles2n64` | Screen stayed black |
| Bomberman 64 - The Second Attack! (USA) | `n64/Bomberman 64 - The Second Attack! (USA).z64` | system default (`mupen64plus-auto`) | `mupen64plus-gles2rice` | Screen stayed black |
| Bradley Trainer | `arcade/bradley.zip` | `lr-mame2015` | `lr-mame2003` | Its files are missing for MAME 2015 |
| Bubble Memories: The Story of Bubble Bobble III (Ver 2.4O 1996/02/15) | `arcade/bubblem.zip` | `lr-mame2010` | `lr-mame2003` | One file is missing for MAME 2010 |
| Cyvern - The Dragon Weapons (US) | `arcade/cyvern.zip` | `lr-mame2010` | `lr-fbneo` | Needs a Super Kaneko Nova system file, now installed |
| Dirt Fox (Japan) | `arcade/dirtfoxj.zip` | `lr-mame2003` | `lr-fbneo` | Stopped at a steering test |
| Dragonninja (Japan) | `arcade/drgninja.zip` | system default (`lr-mame2003`) | `lr-mame2010` | One file is missing for MAME 2003 |
| Fighting Soccer (Joystick hack bootleg) | `arcade/fsoccerb.zip` | `lr-fbneo` | `lr-mame2010` | FBNeo marks this set as not working |
| G-loc Air Battle (World) | `arcade/gloc.zip` | `lr-mame2010` | `lr-fbneo` | Two files are missing for MAME 2010 |
| Hacha Mecha Fighter (19th Sep. 1991, protected) | `arcade/hachamf.zip` | system default (`lr-mame2003`) | `lr-fbalpha2012` | One file is missing for MAME 2003 |
| Land Maker (Ver 2.01J 1998/06/01) | `arcade/landmakr.zip` | `lr-mame2003` | `lr-mame2010` | Stopped at a test switch message |
| Lode Runner: The Dig Fight (ver. B) | `arcade/loderndf.zip` | `lr-fbneo` | `lr-mame2003` | Much faster in MAME 2003 |
| Prime Goal Ex (Japan, PG1/VER.A) | `arcade/primglex.zip` | `lr-mame2003` | `lr-mame2003-plus` | Crashed RetroArch |
| Rumba Lumber | `arcade/rumba.zip` | `lr-mame2000` | `lr-mame2015` | One file is missing for every other emulator |
| Shingen Samurai-fighter (Japan, English) | `arcade/tshingen.zip` | `lr-fbneo` | `lr-mame2010` | FBNeo marks this set as not working |
| Snapper (Korea) | `arcade/snapper.zip` | `lr-fbneo` | `lr-mame2010` | Screen stayed black |
| Super Chase - Criminal Termination (World) | `arcade/superchs.zip` | `lr-mame2010` | `lr-mame2003` | One file is missing for MAME 2010 |
| Tetris The Grand Master (Japan 980710) | `arcade/tgmj.zip` | `lr-mame2015` | `lr-mame2010` | Needs a Capcom board system file, now installed |

The Bomberman 64 games keep the same emulator and controls; only the video plugin changed.

`advmame-0.94` was selected for eleven of them, but that version is not installed.

- **Title Fight** uses MAME 2003-Plus because it connects the neighbouring joystick as the second fist. FBNeo leaves the second stick unconnected.
- **SegaSonic The Hedgehog** uses FBNeo, which lists it as working; the MAME versions here list it as preliminary. FBNeo reads the joystick, not the trackball.
- **Aero Fighters 2** was set to MAME 2003, which looks for the Neo Geo BIOS beside the game and does not find it. FBNeo reads it from the BIOS folder.

## Moved to run faster

These 25 games already started, but ran slowly. On December 25, 2026 each was moved to an installed emulator that runs it much faster, after a real launch on the cabinet screen confirmed the picture and speed. [Game speed](GAME_SPEED.md) gives the figures. Some buttons sit in a different place in the new emulator, so the guides and lights were updated.

| Game | Entry | Before | Now |
|---|---|---|---|
| Blade Master (World) | `arcade/bmaster.zip` | `lr-fbneo` | `lr-mame2003` |
| Clutch Hitter (US, FD1094 317-0176) | `arcade/cltchitr.zip` | `lr-fbneo` | `lr-mame2010` |
| Darius II (triple screen, Japan) | `arcade/darius2.zip` | `lr-fbneo` | `lr-mame2003` |
| Dead Connection (World) | `arcade/deadconx.zip` | `lr-fbneo` | `lr-mame2003` |
| Desert Breaker (World, FD1094 317-0196) | `arcade/desertbr.zip` | `lr-fbneo` | `lr-mame2010` |
| Dragonball Z 2 - Super Battle | `arcade/dbz2.zip` | `lr-fbneo` | `lr-mame2003` |
| Galactic Storm (Japan) | `arcade/galastrm.zip` | `lr-mame2010` | `lr-fbneo` |
| Golden Tee '98 (v1.10) | `arcade/gt98.zip` | `lr-mame2010` | `lr-mame2003-plus` |
| Golden Tee '99 (v1.00) | `arcade/gt99.zip` | `lr-mame2010` | `lr-mame2003-plus` |
| Golden Tee 2k (v1.00) | `arcade/gt2k.zip` | `lr-mame2010` | `lr-mame2003-plus` |
| Golden Tee Classic (v1.00) | `arcade/gtclassc.zip` | `lr-mame2010` | `lr-mame2003-plus` |
| Gun Master | `arcade/gunmast.zip` | `lr-mame2010` | `lr-mame2003-plus` |
| Gunbarich | `arcade/gnbarich.zip` | `lr-fbneo` | `lr-mame2003-plus` |
| Gunbird 2 | `arcade/gunbird2.zip` | `lr-fbneo` | `lr-mame2003` |
| Gunforce - Battle Fire Engulfed Terror Island (World) | `arcade/gunforce.zip` | `lr-fbneo` | `lr-mame2003` |
| Hook (World) | `arcade/hook.zip` | `lr-fbneo` | `lr-mame2003` |
| Hyper Duel (Japan set 1) | `arcade/hyprduel.zip` | `lr-mame2010` | `lr-mame2003-plus` |
| In the Hunt (World) | `arcade/inthunt.zip` | `lr-fbneo` | `lr-mame2003` |
| Kabuki-Z (World) | `arcade/kabukiz.zip` | `lr-mame2010` | `lr-mame2003-plus` |
| Metal Black (World) | `arcade/metalb.zip` | `lr-fbneo` | `lr-mame2003` |
| Night Slashers (Korea Rev 1.3, DE-0397-0 PCB) | `arcade/nslasher.zip` | `lr-mame2010` | `lr-mame2003` |
| Strikers 1945 II | `arcade/s1945ii.zip` | `lr-fbneo` | `lr-mame2003` |
| Strikers 1945 III (World) / Strikers 1999 (Japan) | `arcade/s1945iii.zip` | `lr-fbneo` | `lr-mame2003` |
| The Ninja Warriors (World, later version) | `arcade/ninjaw.zip` | `lr-fbneo` | `lr-mame2003` |
| Wolf Pack (Prototype) | `arcade/wolfpack.zip` | `lr-mame2010` | `lr-mame2003` |

On December 26 two more were moved: Buggy Boy (`arcade/buggyboy.zip`, `lr-mame2015` to `lr-mame2010`) for speed, and Teeter Torture (`arcade/teetert.zip`, `lr-mame2010` to `lr-mame2003-plus`) because it never got past its first screen. The files from before are in `/home/pi/.local/share/zanycade/emulator-backups/tmperlt2sql`.

All MAME 2003 games use the 1920x1080 screen since December 25, 2026 (`lr-mame2003 = "DMT-82"` in `/opt/retropie/configs/all/videomodes.cfg`). The earlier 1024x768 setting hid the left and right edges of the game behind the side artwork. It is kept in `/home/pi/.local/share/zanycade/emulator-backups/tmpb4qv5iko`; games near their speed limit ran up to about 10 points faster with it.

The files from before the change are in `/home/pi/.local/share/zanycade/emulator-backups/tmpvtajm4f4`.

## Still not starting

These and a few others are [not in the menu](GAME_START_TESTS.md#disabled-entries).

| Game | Needs |
|---|---|
| Tecmo World Soccer '96 in the Neo Geo menu | The Neo Geo folder has no system file for MAME 2010. Use the entry in the Arcade menu |
| Critter Crusher | No installed emulator runs it |

The original settings are in `~/.local/share/zanycade/emulator-backups/` on the cabinet. To undo one game, choose its emulator from the runcommand menu while it loads.
