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

151 games lack a file that FBNeo lists. **144 start anyway**, because the missing files are optional. A file list alone therefore does not show that a game is broken.

Seven closed the test program and still need a launch on the cabinet: Aurail (set 3, US, unprotected), Bay Route (set 3, World, FD1094 317-0116), Cabal (World, Joystick), Cotton: Fantastic Night Dreams (set 4, World, FD1094 317-0181a), Image Fight (World, revision A), Tough Turf (set 2, Japan, 8751 317-0104), Wonder Boy III - Monster Lair (set 6, World, System 16B, 8751 317-0098).

## Need a system file beside the game

These games do not start today. MAME reads system (BIOS) files only from the game's own folder, and the cabinet keeps them in the BIOS folder. The test placed copies beside the games in a temporary folder.

| System | Start with the file | Speed | Still do not work |
|---|---|---|---|
| Data East cassette | 14: Disco No.1 (DECO Cassette) (DECO Cassette, US); Fighting Ice Hockey (DECO Cassette, US); Flying Ball (DECO Cassette, US); Cluster Buster (DECO Cassette, US); Rootin' Tootin' / La-pa-pa (DECO Cassette, US); Night Star (DECO Cassette, US, set 1); Peter Pepper's Ice Cream Factory (DECO Cassette, US, set 1); Pro Bowling (DECO Cassette, US); Tournament Pro Golf (DECO Cassette, US); Pro Soccer (Cassette); Pro Tennis (DECO Cassette, US); Scrum Try (DECO Cassette, US, set 1); Super Astro Fighter (DECO Cassette, US); Terranean (DECO Cassette, US) | full speed; each loads its tape first |  |
| Century CVS | 11: Video Eight Ball; Cosmos; Dazzler; Gold Bug; Heart Attack; Hunchback (set 1); Hunchback at the Olympics; Logger (Rev.3); Radar Zone; Space Fortress (CVS); Superbike | full speed or close |  |
| Tecmo PlayStation board | 8: 1 On 1 Government (Japan); Flame Gunner; Gallop Racer 3 (Export); Logic Pro Adventure (Japan); Monster Farm Jump (Japan); The Block Kuzushi (Japan); Tecmo World Cup Millennium (Japan); Tondemo Crisis (Japan) | about half speed |  |
| Sega ST-V | 7: Baku Baku Animal (J 950407 V1.000); Columns '97 (JET 961209 V1.000); Hanagumi Taisen Columns - Sakura Wars (J 971007 V1.010); Mausuke no Ojama the World (J 960314 V1.000); Puyo Puyo Sun (J 961115 V0.001); Shienryu (JUET 961226 V1.000); Winter Heat (JUET 971012 V1.000) | about 9 frames a second, too slow to play | Astra SuperStars (J 980514 V1.002) (stalls); Critter Crusher (EA 951204 V1.000) (stalls); Guardian Force (JUET 980318 V0.105) (stalls); Groove on Fight - Gouketsuji Ichizoku 3 (J 970416 V1.001) (stalls); Pebble Beach - The Great Shot (JUE 950913 V0.990) (stalls); Princess Clara Daisakusen (J 960910 V1.000) (stalls); Soukyugurentai / Terra Diver (JUET 960821 V1.000) (stalls); Steep Slope Sliders (JUET 981110 V1.000) (stalls) |
| Konami GX | 4: Crazy Cross (ver JAA); Rushing Heroes (ver UAB); Soccer Superstars (ver EAC); Versus Net Soccer (ver EAD) | one full speed, three about half |  |
| Max-A-Flex | 3: Astro Chase (Max-A-Flex); Bristles (Max-A-Flex); Flip and Flop (Max-A-Flex) | full speed or close |  |
| Crystal System | 2: The Crystal of Kings; Evolution Soccer | about half speed |  |
| Taito PlayStation board | 2: G-darius Ver.2 (Ver 2.03J); Super Football Champ (Ver 2.5O) | about a third |  |
| Capcom PlayStation board | 1: Gallop Racer (English Ver 10.17.K) | about half speed |  |
| Neo Geo | 1: Tecmo World Soccer '96 | full speed or close |  |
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
