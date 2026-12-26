# Game start tests

Games are started in the cabinet's own emulators, given a virtual coin and Start, and photographed. This finds games that do not run, without using the screen or touching saved settings. Tested December 24, 2026.

## Whole library

Every entry was started on December 24, 2026: 2,152 arcade and Neo Geo games and 406 console games in their own emulators without using the screen, the rest on the cabinet screen. Games that looked blank, frozen or crashed were run again for longer, then tried in every other installed emulator, then launched on the screen. Steam Link was left out because opening it can download files, so it is untested.

- **All but nine of the tested entries start.** Those nine, one factory test board and the games that are too slow to play are [not in the menu](#disabled-entries).
- Nineteen games start because they were [moved to another emulator](EMULATOR_CHOICES.md).
- A start means the game reached a picture within a few seconds of starting. It does not prove that it can be played to the end. 881 games whose first picture was a start-up or text screen were run again on December 25 for up to 45 seconds or 4,500 pictures. Nearly all went on to their title screen or into play; the ones that needed help are under [Games that need a step to start](#games-that-need-a-step-to-start).
- Hard Drivin' stopped at a one-time setup of its wheel, shifter, seat and brake. That was completed on December 25, 2026 and saved, so it now goes straight to the game. If it ever asks again, press Start after each step: hold the stick left, then right; hold the P2 stick up and left, then down and right; press Start twice for the seat; then pull the P1 stick down and let go for the brake. Hard Drivin's Airborne had a similar setup and has also passed it. Both are now [hidden because they are too slow](GAME_SPEED.md#hidden-from-the-menu).
- ZanyBattle v0.1 and v0.2 show an empty gray field; they were not tried with players.

## Games that need a step to start

| Game | Entry | What to do, or what was done |
|---|---|---|
| Complex X, The Electric Yo-Yo, Kram, Space Dungeon | `arcade/complexx.zip`, `arcade/elecyoyo.zip`, `arcade/kram.zip`, `arcade/sdungeon.zip` | Their one-time language menu needs a test key the panel does not have. It was completed once and the saved result installed; they now go straight to the game |
| Speed Ball | `arcade/spdball.zip` | Stopped at "Factory settings restored". Same solution |
| Top Gunner | `arcade/topgunnr.zip` | Its one-time setup is done. At every start press **Start** at the file check message, insert several coins, then press Start. L and R move the throttle |
| TomCat | `arcade/tomcat.zip` | No coin. Roll the trackball until the cursor is on START, then press **A**. The stick also moves the cursor, but it does not stay where it is put |
| Orbit | `arcade/orbit.zip` | For two players. Insert a coin, then choose a game: **Start** negative gravity, **L** zero gravity, **R** black hole, **A** space stations |
| Teeter Torture | `arcade/teetert.zip` | Stopped at "Please stand by" in MAME 2010; moved to MAME 2003-Plus, where it plays |

The saved setups and control files are kept in `/home/pi/.local/share/zanycade/setup-saves/` on the cabinet, with the versions from before in `before/`.

## Disabled entries

The 48 games that are too slow to play are listed on the [Game speed](GAME_SPEED.md#hidden-from-the-menu) page. The others:

Nothing was deleted. EmulationStation lists a file only if its name ends in a known extension, so `.disabled` was added to the end of each file name below. To bring one back, remove `.disabled` and restart EmulationStation. The list with checksums is in `/home/pi/.local/share/zanycade/disabled-games/receipt.json` on the cabinet.

The `<hidden>` mark in `gamelist.xml` is not enough: EmulationStation applies it only in Kiosk mode, and the cabinet uses Full mode.

| Game | Entry | Reason |
|---|---|---|
| Pig Newton (version C) | `arcade/pignewt.zip` | One chip was never copied; every emulator shows only blue lines |
| Star Soldier: Vanishing Earth | `arcade/starsldr.zip` | `pifdata.bin`, `normpnt.rom` and `normslp.rom` are missing |
| Hyper Athlete | `arcade/hyperath.zip` | `999a01.7e` and the disc image are missing |
| Critter Crusher | `arcade/critcrsh.zip` | Stalls or fails in every installed emulator |
| Speedball 2 Evolution | `pspminis/Speedball 2 - Evolution (USA).cso` | Black screen in all three PSP emulators |
| Kirby: Tilt 'n' Tumble | `gbc/Kirby - Tilt 'n' Tumble (USA).zip` | Played by tilting the console; stops at the balance screen |
| R-Type Delta | `psx/R-Type Delta (USA).PBP` | Damaged file. The `.chd` copy works and stays in the menu |
| Tecmo World Soccer '96 | `neogeo/tws96.zip` | No system file in that folder. The Arcade entry works and stays in the menu |
| Target Panic | `arcade/tgtpanic.zip` | A Konami board for testing cabinets, not a game. Its "OK" screen is all it does |
| PGM | `arcade/pgm.zip` | A system file, not a game |

PGM keeps its file name because PGM games need it; EmulationStation leaves it out of the menu by itself, as it does most system files. It does not know `cvs`, so a copy of its list with that name added is in `/opt/retropie/configs/all/emulationstation/resources/mamebioses.xml`.

## Moved to another emulator

All 22 games that were first given a [new emulator](EMULATOR_CHOICES.md) start. [Game speed](GAME_SPEED.md) lists the ones that run slower than the original.

Star Wars was also launched normally on the cabinet screen: the game, side guide, full guide and button lights all worked.

## FBNeo games

151 games lack a file that FBNeo lists. **All 151 start anyway**, because the missing files are optional. A file list alone therefore does not show that a game is broken.

Seven of them closed the headless test program, so they were started in the cabinet's own RetroArch instead. All seven run: Aurail, Bay Route, Cabal, Cotton: Fantastic Night Dreams, Image Fight, Tough Turf and Wonder Boy III - Monster Lair.

## System files added beside the games

MAME reads system (BIOS) files only from the game's own folder, and the cabinet kept them in the BIOS folder. On December 24, 2026 ten archives were added to `/home/pi/RetroPie/roms/arcade`, built from the cabinet's own BIOS folder: `tps`, `stvbios`, `maxaflex`, `decocass`, `cvs`, `konamigx`, `crysbios`, `taitofx1`, `cpzn1` and `neogeo`. Nothing was replaced. **60 of the 63 games now start.** They were tested again from the real folder.

Tecmo World Soccer '96 and Baku Baku Animal also needed an emulator that knows them. Seven ST-V games stalled in MAME 2010 once they found the file, so they now use MAME 2003, where they start and can be closed normally. See [emulator choices](EMULATOR_CHOICES.md).

- Two more were added later the same day: `cpzn2`, from a chip already inside `strider2.zip`, and `skns`, from the loose files in the BIOS folder. Their list and checksums are in `receipt-2.json` in the same place.
- The archives do not appear in the Arcade menu. They are not games.
- FBNeo finds `neogeo.zip` in this folder first, so it contains everything from the BIOS folder's copy plus the names MAME expects. Ten Neo Geo games were tested with it before installation and behave as before.
- The file list and checksums are in `/home/pi/.local/share/zanycade/bios-copies/receipt.json` on the cabinet. Deleting those ten files undoes the change.

Speeds are from the later [speed tests](GAME_SPEED.md).

| System | Start with the file | Speed | Still do not work |
|---|---|---|---|
| Data East cassette | 14: Disco No.1 (DECO Cassette) (DECO Cassette, US); Fighting Ice Hockey (DECO Cassette, US); Flying Ball (DECO Cassette, US); Cluster Buster (DECO Cassette, US); Rootin' Tootin' / La-pa-pa (DECO Cassette, US); Night Star (DECO Cassette, US, set 1); Peter Pepper's Ice Cream Factory (DECO Cassette, US, set 1); Pro Bowling (DECO Cassette, US); Tournament Pro Golf (DECO Cassette, US); Pro Soccer (Cassette); Pro Tennis (DECO Cassette, US); Scrum Try (DECO Cassette, US, set 1); Super Astro Fighter (DECO Cassette, US); Terranean (DECO Cassette, US) | full speed; each loads its tape first |  |
| Century CVS | 11: Video Eight Ball; Cosmos; Dazzler; Gold Bug; Heart Attack; Hunchback (set 1); Hunchback at the Olympics; Logger (Rev.3); Radar Zone; Space Fortress (CVS); Superbike | full speed or close |  |
| Tecmo PlayStation board | 8: 1 On 1 Government (Japan); Flame Gunner; Gallop Racer 3 (Export); Logic Pro Adventure (Japan); Monster Farm Jump (Japan); The Block Kuzushi (Japan); Tecmo World Cup Millennium (Japan); Tondemo Crisis (Japan) | a quarter to half speed |  |
| Sega ST-V | 14: Astra SuperStars; Baku Baku Animal; Columns '97; Groove on Fight; Guardian Force; Hanagumi Taisen Columns; Mausuke no Ojama the World; Pebble Beach; Princess Clara Daisakusen; Puyo Puyo Sun; Shienryu; Soukyugurentai / Terra Diver; Steep Slope Sliders; Winter Heat | about a third of full speed | Critter Crusher (MAME 2010 stalls while loading it; no other installed emulator knows it) |
| Konami GX | 4: Crazy Cross (ver JAA); Rushing Heroes (ver UAB); Soccer Superstars (ver EAC); Versus Net Soccer (ver EAD) | one full speed, three about a third |  |
| Max-A-Flex | 3: Astro Chase (Max-A-Flex); Bristles (Max-A-Flex); Flip and Flop (Max-A-Flex) | full speed or close |  |
| Crystal System | 2: The Crystal of Kings; Evolution Soccer | 65% and 88% |  |
| Taito PlayStation board | 2: G-darius Ver.2 (Ver 2.03J); Super Football Champ (Ver 2.5O) | 28% and 55% |  |
| Capcom PlayStation board | 1: Gallop Racer (English Ver 10.17.K) | 57% |  |
| Neo Geo | 1: Tecmo World Soccer '96 (Arcade menu; the copy in the Neo Geo menu still does not start) | full speed or close |  |
| Super Kaneko Nova | 1: Cyvern - The Dragon Weapons (US) (FBNeo) | 67% |  |
| Capcom PlayStation board 2 | 1: Tetris The Grand Master (MAME 2010) | 41% |  |
| Konami GV | 0:  |  | Hyper Athlete (GV021 Japan 1.00) (own files missing) |

## Run it again

`tools/test_game_start.py` tests any games by catalogue name and can draw before and after pictures. `--bios` tries a system file fix without changing the game folder. It stops if someone is playing.

For a launch on the real screen, let the game close by itself. Cutting one off while it was closing locked the graphics chip, which only a restart clears.
