# Game start tests

Games are started in the cabinet's own emulators, given a virtual coin and Start, and photographed. This finds games that do not run, without using the screen or touching saved settings. Tested December 24, 2026.

## Moved to another emulator

All 22 games in [emulator choices](EMULATOR_CHOICES.md) start. Speed was measured one game at a time during the first seconds, so play may differ.

| Game | Speed on the Raspberry Pi 3 |
|---|---|
| Arch Rivals | About 10 frames a second; too slow to play. The other emulators are slower or do not start it |
| SegaSonic The Hedgehog | About 18 frames a second; too slow to play. MAME 2003 is faster but reports that the game does not work |
| Title Fight | About half speed; the other emulators are slower |
| Star Wars, Omega Race, Spy Hunter II, Undercover Cops | Full speed or close |
| The other fifteen | Not measured alone |

Star Wars was also launched normally on the cabinet screen: the game, side guide, full guide and button lights all worked.

## FBNeo games

151 games lack a file that FBNeo lists. **All 151 start anyway**, because the missing files are optional. A file list alone therefore does not show that a game is broken.

Seven of them closed the headless test program, so they were started in the cabinet's own RetroArch instead. All seven run: Aurail, Bay Route, Cabal, Cotton: Fantastic Night Dreams, Image Fight, Tough Turf and Wonder Boy III - Monster Lair.

## System files added beside the games

MAME reads system (BIOS) files only from the game's own folder, and the cabinet kept them in the BIOS folder. On December 24, 2026 ten archives were added to `/home/pi/RetroPie/roms/arcade`, built from the cabinet's own BIOS folder: `tps`, `stvbios`, `maxaflex`, `decocass`, `cvs`, `konamigx`, `crysbios`, `taitofx1`, `cpzn1` and `neogeo`. Nothing was replaced. **60 of the 63 games now start.** They were tested again from the real folder.

Tecmo World Soccer '96 and Baku Baku Animal also needed an emulator that knows them. Seven ST-V games stalled in MAME 2010 once they found the file, so they now use MAME 2003, where they start and can be closed normally. See [emulator choices](EMULATOR_CHOICES.md).

- The archives can appear as entries in the Arcade menu. They are not games.
- FBNeo finds `neogeo.zip` in this folder first, so it contains everything from the BIOS folder's copy plus the names MAME expects. Ten Neo Geo games were tested with it before installation and behave as before.
- The file list and checksums are in `/home/pi/.local/share/zanycade/bios-copies/receipt.json` on the cabinet. Deleting those ten files undoes the change.

| System | Start with the file | Speed | Still do not work |
|---|---|---|---|
| Data East cassette | 14: Disco No.1 (DECO Cassette) (DECO Cassette, US); Fighting Ice Hockey (DECO Cassette, US); Flying Ball (DECO Cassette, US); Cluster Buster (DECO Cassette, US); Rootin' Tootin' / La-pa-pa (DECO Cassette, US); Night Star (DECO Cassette, US, set 1); Peter Pepper's Ice Cream Factory (DECO Cassette, US, set 1); Pro Bowling (DECO Cassette, US); Tournament Pro Golf (DECO Cassette, US); Pro Soccer (Cassette); Pro Tennis (DECO Cassette, US); Scrum Try (DECO Cassette, US, set 1); Super Astro Fighter (DECO Cassette, US); Terranean (DECO Cassette, US) | full speed; each loads its tape first |  |
| Century CVS | 11: Video Eight Ball; Cosmos; Dazzler; Gold Bug; Heart Attack; Hunchback (set 1); Hunchback at the Olympics; Logger (Rev.3); Radar Zone; Space Fortress (CVS); Superbike | full speed or close |  |
| Tecmo PlayStation board | 8: 1 On 1 Government (Japan); Flame Gunner; Gallop Racer 3 (Export); Logic Pro Adventure (Japan); Monster Farm Jump (Japan); The Block Kuzushi (Japan); Tecmo World Cup Millennium (Japan); Tondemo Crisis (Japan) | about half speed |  |
| Sega ST-V | 14: Astra SuperStars; Baku Baku Animal; Columns '97; Groove on Fight; Guardian Force; Hanagumi Taisen Columns; Mausuke no Ojama the World; Pebble Beach; Princess Clara Daisakusen; Puyo Puyo Sun; Shienryu; Soukyugurentai / Terra Diver; Steep Slope Sliders; Winter Heat | under 10 frames a second, too slow to play | Critter Crusher (MAME 2010 stalls while loading it; no other installed emulator knows it) |
| Konami GX | 4: Crazy Cross (ver JAA); Rushing Heroes (ver UAB); Soccer Superstars (ver EAC); Versus Net Soccer (ver EAD) | one full speed, three about half |  |
| Max-A-Flex | 3: Astro Chase (Max-A-Flex); Bristles (Max-A-Flex); Flip and Flop (Max-A-Flex) | full speed or close |  |
| Crystal System | 2: The Crystal of Kings; Evolution Soccer | about half speed |  |
| Taito PlayStation board | 2: G-darius Ver.2 (Ver 2.03J); Super Football Champ (Ver 2.5O) | about a third |  |
| Capcom PlayStation board | 1: Gallop Racer (English Ver 10.17.K) | about half speed |  |
| Neo Geo | 1: Tecmo World Soccer '96 (Arcade menu; the copy in the Neo Geo menu still does not start) | full speed or close |  |
| Super Kaneko Nova | 0:  |  | Cyvern - The Dragon Weapons (US) (own files missing) |
| Konami GV | 0:  |  | Hyper Athlete (GV021 Japan 1.00) (own files missing) |

## Missing one of their own files

| Game | Missing |
|---|---|
| Bubble Memories: The Story of Bubble Bobble III (Ver 2.4O 1996/02/15) | `bubblem.nv` |
| Dragonninja (Japan) | `drgninja.25` |
| G-loc Air Battle (World) | `epr-13170.25`, `epr-13169.24` |
| Hacha Mecha Fighter (19th Sep. 1991, protected) | `hmf_04.rom` |
| Pig Newton (version C) | `cpu.u25` |
| Rumba Lumber | `a23_11.bin` |
| Star Soldier: Vanishing Earth | `pifdata.bin`, `normpnt.rom`, `normslp.rom` |
| Super Chase - Criminal Termination (World) | `eeprom-superchs.bin` |

## Run it again

`tools/test_game_start.py` tests any games by catalogue name and can draw before and after pictures. `--bios` tries a system file fix without changing the game folder. It stops if someone is playing.

For a launch on the real screen, let the game close by itself. Cutting one off while it was closing locked the graphics chip, which only a restart clears.
