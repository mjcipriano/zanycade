# Game speed

How fast games run on the cabinet's Raspberry Pi 3, and what was changed to make slow ones faster. Measured December 25 and 26, 2026. 100% is the speed of the original machine.

## How speed was measured

- 536 games were timed in their own emulators without using the screen.
- Every game in the two tables below was then launched normally on the cabinet screen, given a coin and Start, and played with random button presses. **Now** is the middle value of those readings. **Before** is usually from the timing without the screen, which can read a little high.
- MAME 2003 and MAME 2003-Plus tell RetroArch nothing about pictures they skip, so their speed is read from the emulator's own frame counter.
- MAME 2003 games were measured at 1920x1080, which they have used since December 25, 2026.
- Speed changes with what is on the screen, so busy scenes can be slower. Where a game shows a lower number now than before, the earlier one came from a title screen or from the lower resolution.

## Moved to a faster emulator

| Game | Entry | Before | Now | Speed before | Speed now |
|---|---|---|---|---|---|
| Blade Master (World) | `arcade/bmaster.zip` | `lr-fbneo` | `lr-mame2003` | 84% | 100% |
| Buggy Boy/speed Buggy (cockpit) | `arcade/buggyboy.zip` | `lr-mame2015` | `lr-mame2010` | 43% | 87% |
| Clutch Hitter (US, FD1094 317-0176) | `arcade/cltchitr.zip` | `lr-fbneo` | `lr-mame2010` | 65% | 99% |
| Darius II (triple screen, Japan) | `arcade/darius2.zip` | `lr-fbneo` | `lr-mame2003` | 53% | 99% |
| Dead Connection (World) | `arcade/deadconx.zip` | `lr-fbneo` | `lr-mame2003` | 58% | 100% |
| Desert Breaker (World, FD1094 317-0196) | `arcade/desertbr.zip` | `lr-fbneo` | `lr-mame2010` | 65% | 93% |
| Dragonball Z 2 - Super Battle | `arcade/dbz2.zip` | `lr-fbneo` | `lr-mame2003` | 68% | 92% |
| Galactic Storm (Japan) | `arcade/galastrm.zip` | `lr-mame2010` | `lr-fbneo` | stopped | 62% |
| Golden Tee '98 (v1.10) | `arcade/gt98.zip` | `lr-mame2010` | `lr-mame2003-plus` | 81% | 95% |
| Golden Tee '99 (v1.00) | `arcade/gt99.zip` | `lr-mame2010` | `lr-mame2003-plus` | 78% | 92% |
| Golden Tee 2k (v1.00) | `arcade/gt2k.zip` | `lr-mame2010` | `lr-mame2003-plus` | 81% | 91% |
| Golden Tee Classic (v1.00) | `arcade/gtclassc.zip` | `lr-mame2010` | `lr-mame2003-plus` | 82% | 91% |
| Gun Master | `arcade/gunmast.zip` | `lr-mame2010` | `lr-mame2003-plus` | 85% | 100% |
| Gunbarich | `arcade/gnbarich.zip` | `lr-fbneo` | `lr-mame2003-plus` | 64% | 100% |
| Gunbird 2 | `arcade/gunbird2.zip` | `lr-fbneo` | `lr-mame2003` | 66% | 100% |
| Gunforce - Battle Fire Engulfed Terror Island (World) | `arcade/gunforce.zip` | `lr-fbneo` | `lr-mame2003` | 77% | 100% |
| Hook (World) | `arcade/hook.zip` | `lr-fbneo` | `lr-mame2003` | 80% | 100% |
| Hyper Duel (Japan set 1) | `arcade/hyprduel.zip` | `lr-mame2010` | `lr-mame2003-plus` | 34% | 96% |
| In the Hunt (World) | `arcade/inthunt.zip` | `lr-fbneo` | `lr-mame2003` | 82% | 100% |
| Kabuki-Z (World) | `arcade/kabukiz.zip` | `lr-mame2010` | `lr-mame2003-plus` | 63% | 100% |
| Metal Black (World) | `arcade/metalb.zip` | `lr-fbneo` | `lr-mame2003` | 61% | 100% |
| Night Slashers (Korea Rev 1.3, DE-0397-0 PCB) | `arcade/nslasher.zip` | `lr-mame2010` | `lr-mame2003` | 73% | 95% |
| Strikers 1945 II | `arcade/s1945ii.zip` | `lr-fbneo` | `lr-mame2003` | 65% | 100% |
| Strikers 1945 III (World) / Strikers 1999 (Japan) | `arcade/s1945iii.zip` | `lr-fbneo` | `lr-mame2003` | 67% | 100% |
| The Ninja Warriors (World, later version) | `arcade/ninjaw.zip` | `lr-fbneo` | `lr-mame2003` | 45% | 100% |
| Wolf Pack (Prototype) | `arcade/wolfpack.zip` | `lr-mame2010` | `lr-mame2003` | 17% | 100% |

Wolf Pack has no sound in MAME 2003.

## Faster settings, same emulator

Each game has its own settings file in `/opt/retropie/configs/all/retroarch/config/<emulator>/<game>.opt`; other games are not affected. Drawing fewer pictures makes movement less smooth, but the game itself keeps its speed. MAME 2003 has stronger levels, but in most games they freeze the picture, so only levels that were seen to keep it moving are used.

| Game | Entry | Setting | Speed before | Speed now |
|---|---|---|---|---|
| A.B. Cop (World, FD1094 317-0169b) | `arcade/abcop.zip` | draws every second picture | 69% | 81% |
| After Burner II | `arcade/aburner2.zip` | draws every second picture | 76% | 88% |
| Air Assault (World) | `arcade/airass.zip` | draws every second picture | 77% | 89% |
| Alien Challenge (World) | `arcade/aliencha.zip` | draws every second picture | 75% | 100% |
| Alien Storm (World, 2 Players, FD1094 317-0154) | `arcade/astorm.zip` | draws every second picture | 66% | 87% |
| Alien Syndrome (set 4, System 16B, unprotected) | `arcade/aliensyn.zip` | draws every second picture | 70% | 87% |
| Apb - All Points Bulletin (rev 7) | `arcade/apb.zip` | draws every second picture | 84% | 84% |
| Aqua Jack (World) | `arcade/aquajack.zip` | draws every second picture | 85% | 100% |
| Arabian Magic (Ver 1.0O 1992/07/06) | `arcade/arabianm.zip` | draws about half the pictures | 75% | 99% |
| Asteroids Deluxe (rev 3) | `arcade/astdelux.zip` | lines drawn at 640x480; vector antialias disabled; draws 2 of 3 pictures | 32% | 100% |
| Asura Buster - Eternal Warriors (Japan) | `arcade/asurabus.zip` | draws every third picture | 72% | 87% |
| Baku Baku Animal (J 950407 V1.000) | `arcade/bakubaku.zip` | draws 1 of 3 pictures | 33% | 66% |
| Barrier | `arcade/barrier.zip` | lines drawn at 640x480 | 45% | 100% |
| Best Bout Boxing | `arcade/bbbxing.zip` | draws 2 of 3 pictures | 79% | 87% |
| Big Fight - Big Trouble In The Atlantic Ocean | `arcade/bigfight.zip` | draws 1 of 3 pictures | 57% | 89% |
| Black Widow | `arcade/bwidow.zip` | lines drawn at 640x480 | 63% | 100% |
| Bloxeed (Japan, FD1094 317-0139) | `arcade/bloxeed.zip` | draws every third picture | 65% | 100% |
| Bonk's Adventure - Arcade Version | `arcade/bonkadv.zip` | draws every second picture | 89% | 99% |
| Bubble Memories: The Story of Bubble Bobble III (Ver 2.4O 1996/02/15) | `arcade/bubblem.zip` | draws about half the pictures | 80% | 100% |
| Bullet (FD1094 317-0041) | `arcade/bullet.zip` | draws every second picture | 67% | 98% |
| Cleopatra Fortune (Ver 2.1J 1996/09/05) | `arcade/cleopatr.zip` | draws about half the pictures | 76% | 88% |
| Cosmic Chasm (set 1) | `arcade/cchasm.zip` | lines drawn at 640x480 | 38% | 100% |
| Cycle Warriors (rev C) | `arcade/cyclwarr.zip` | draws 1 of 3 pictures | 53% | 92% |
| Cyvern - The Dragon Weapons (US) | `arcade/cyvern.zip` | draws every third picture | 53% | 67% |
| Darius (World, rev 2) | `arcade/darius.zip` | draws every second picture | 72% | 88% |
| Dark Edge (World) | `arcade/darkedge.zip` | draws 1 of 4 pictures | 38% | 72% |
| Discs Of Tron (Upright) | `arcade/dotron.zip` | draws 2 of 3 pictures | 87% | 100% |
| DoDonPachi II - Bee Storm (World, ver. 102) | `arcade/ddp2.zip` | draws every second picture | 64% | 94% |
| Dodgem | `arcade/dodgem.zip` | draws 1 of 3 pictures | 73% | 97% |
| Dragon Ball Z V.r.v.s. (Japan) | `arcade/dbzvrvs.zip` | draws 1 of 4 pictures | 35% | 65% |
| Dragon Master | `arcade/drgnmst.zip` | draws every second picture | 87% | 100% |
| DragonBall Z (rev B) | `arcade/dbz.zip` | draws every second picture | 70% | 98% |
| Dungeon Magic (Ver 2.2O 1994/04/08) | `arcade/lightbr.zip` | draws 1 of 4 pictures | 58% | 81% |
| Espgaluda (2003/10/15 Master Ver) | `arcade/espgal.zip` | draws every third picture | 63% | 100% |
| Excite League (FD1094 317-0079) | `arcade/exctleag.zip` | draws every second picture | 50% | 80% |
| Fighter's History (World ver 43-09, DE-0395-1 PCB) | `arcade/fghthist.zip` | draws 1 of 3 pictures | 68% | 92% |
| Final Fight 2 (SNES bootleg) | `arcade/ffight2b.zip` | draws 1 of 3 pictures | 54% | 89% |
| Final Lap (Rev E) | `arcade/finallap.zip` | draws about half the pictures | 31% | 99% |
| Final Lap 2 | `arcade/finalap2.zip` | draws 1 of 3 pictures | 70% | 99% |
| Final Lap 3 (World, set 1) | `arcade/finalap3.zip` | draws every second picture | 72% | 99% |
| Final Lap R (rev. B) | `arcade/finalapr.zip` | draws 1 of 3 pictures | 55% | 67% |
| Flash Point (set 2, Japan, FD1094 317-0127A) | `arcade/fpoint.zip` | draws every second picture | 67% | 99% |
| Four Trax | `arcade/fourtrax.zip` | draws 1 of 3 pictures | 88% | 99% |
| Freeze (Atari, prototype, English voice, 96/10/25) | `arcade/freezeat.zip` | draws 1 of 4 pictures | 38% | 71% |
| G-Stream G2020 | `arcade/gstream.zip` | draws 1 of 4 pictures | 27% | 48% |
| Gun & Frontier (World) | `arcade/gunfront.zip` | draws every second picture | 73% | 99% |
| Hammer Away (Japan, prototype) | `arcade/hamaway.zip` | draws every third picture | 67% | 96% |
| Hanagumi Taisen Columns - Sakura Wars (J 971007 V1.010) | `arcade/hanagumi.zip` | draws 1 of 3 pictures | 32% | 76% |
| Heavyweight Champ | `arcade/hwchamp.zip` | draws every third picture | 53% | 75% |
| Hellfire (2P set) | `arcade/hellfire.zip` | draws every second picture | 88% | 100% |
| Hoops'96 (Europe/Asia 2.0) | `arcade/hoops96.zip` | draws 1 of 3 pictures | 74% | 100% |
| Jumping Break | `arcade/jmpbreak.zip` | draws 1 of 3 pictures | 83% | 94% |
| Jurassic Park (World) | `arcade/jpark.zip` | draws 1 of 3 pictures | 80% | 85% |
| Ketsui: Kizuna Jigoku Tachi (2003/01/01. Master Ver.) | `arcade/ket.zip` | draws every third picture | 68% | 100% |
| Knights of Valour 2 (ver. 107, 102, 100HK) | `arcade/kov2.zip` | draws every second picture | 82% | 99% |
| Knights of Valour 2 Plus - Nine Dragons (ver. M205XX, 200, 100CN) | `arcade/kov2p.zip` | draws every second picture | 84% | 100% |
| Knights of Valour Plus (ver. 119, set 1) | `arcade/kovplus.zip` | draws every second picture | 87% | 96% |
| Knights of Valour Super Heroes Plus (ver. 101) | `arcade/kovshp.zip` | draws every second picture | 78% | 97% |
| Land Maker (Ver 2.01J 1998/06/01) | `arcade/landmakr.zip` | draws 1 of 3 pictures | 71% | 77% |
| Major Havoc (rev 3) | `arcade/mhavoc.zip` | lines drawn at 640x480 | 76% | 100% |
| Major League | `arcade/mjleague.zip` | draws every second picture | 81% | 100% |
| Martial Champion (ver EAB) | `arcade/mtlchamp.zip` | draws every third picture | 67% | 100% |
| Martial Masters (ver. 104, 102, 102US) | `arcade/martmast.zip` | draws every second picture | 74% | 90% |
| Marvel Land (US) | `arcade/marvland.zip` | draws about half the pictures | 82% | 99% |
| Michael Jackson's Moonwalker (World, FD1094/8751 317-0159) | `arcade/mwalk.zip` | draws 1 of 3 pictures | 77% | 100% |
| Mobile Suit Gundam: EX Revue | `arcade/gundamex.zip` | draws every second picture | 73% | 98% |
| Mutant Fighter (World ver EM-5) | `arcade/mutantf.zip` | draws every second picture | 78% | 99% |
| NBA Jam Tournament Edition (rev 4.0 03/23/94) | `arcade/nbajamte.zip` | draws 2 of 3 pictures | 80% | 100% |
| Night Striker (World) | `arcade/nightstr.zip` | draws every second picture | 72% | 90% |
| Nitro Ball (World, set 1) | `arcade/nitrobal.zip` | draws every second picture | 69% | 100% |
| Omega Race (set 1) | `arcade/omegrace.zip` | lines drawn at 640x480 | 49% | 100% |
| Oriental Legend / Xi You Shi E Zhuan (ver. 126) | `arcade/orlegend.zip` | draws every second picture | 80% | 99% |
| Out Run (sitdown/upright, Rev B) | `arcade/outrun.zip` | draws 2 of 3 pictures | 87% | 84% |
| Puyo Puyo Sun (J 961115 V0.001) | `arcade/puyosun.zip` | draws 1 of 3 pictures | 32% | 43% |
| Pu·Li·Ru·La (World) | `arcade/pulirula.zip` | draws every second picture | 66% | 100% |
| Quantum (rev 2) | `arcade/quantum.zip` | lines drawn at 640x480; vector antialias disabled | 30% | 100% |
| Rally Bike | `arcade/rallybik.zip` | draws every second picture | 87% | 100% |
| Recalhorn (Ver 1.42J 1994/5/11, prototype) | `arcade/recalh.zip` | draws 1 of 3 pictures | 82% | 63% |
| Riding Fight (Ver 1.0O) | `arcade/ridingf.zip` | draws about half the pictures | 83% | 97% |
| Ring Rage (Ver 2.3O 1992/08/09) | `arcade/ringrage.zip` | draws about half the pictures | 82% | 100% |
| S.v.g. - Spectral Vs Generation (M68k label V200, ARM label V200, ROM 10/11/05 S.V.) | `arcade/svg.zip` | draws every second picture | 66% | 82% |
| Segasonic The Hedgehog (Japan, rev. C) | `arcade/sonic.zip` | draws every third picture | 18% | 62% |
| Shienryu (JUET 961226 V1.000) | `arcade/shienryu.zip` | draws 1 of 3 pictures | 33% | 55% |
| Shuffleshot (v1.40) | `arcade/shufshot.zip` | draws 2 of 3 pictures | 88% | 90% |
| Solar Quest | `arcade/solarq.zip` | lines drawn at 640x480 | 34% | 100% |
| Solvalou (Japan) | `arcade/solvalou.zip` | draws 1 of 3 pictures | 84% | 75% |
| Sonic Blast Man 2 Special Turbo (SNES bootleg) | `arcade/sblast2b.zip` | draws 1 of 4 pictures | 46% | 60% |
| Space Duel (version 2) | `arcade/spacduel.zip` | lines drawn at 640x480 | 94% | 100% |
| Stadium Cross (World) | `arcade/scross.zip` | draws 1 of 3 pictures | 54% | 74% |
| Star Castle (version 3) | `arcade/starcas.zip` | lines drawn at 640x480 | 50% | 100% |
| Starblade (World) | `arcade/starblad.zip` | draws 1 of 3 pictures | 89% | 76% |
| Sundance | `arcade/sundance.zip` | lines drawn at 640x480; vector antialias disabled; draws 2 of 3 pictures | 29% | 100% |
| Super Invader Attack (bootleg of The Invaders) | `arcade/sia2650.zip` | draws 1 of 3 pictures | 64% | 97% |
| Super League (FD1094 317-0045) | `arcade/suprleag.zip` | draws every second picture | 52% | 85% |
| Super World Stadium '95 (Japan) | `arcade/sws95.zip` | draws 1 of 3 pictures | 68% | 100% |
| Super World Stadium '97 (Japan) | `arcade/sws97.zip` | draws 1 of 3 pictures | 77% | 100% |
| Suzuka 8 Hours (World, Rev C) | `arcade/suzuka8h.zip` | draws about half the pictures | 53% | 99% |
| Suzuka 8 Hours 2 (World, Rev B) | `arcade/suzuk8h2.zip` | draws about half the pictures | 74% | 99% |
| Tailgunner | `arcade/tailg.zip` | lines drawn at 640x480 | 54% | 100% |
| Taito Cup Finals (Ver 1.0O 1993/02/28) | `arcade/cupfinal.zip` | draws 1 of 3 pictures | 56% | 89% |
| Tank 8 (set 1) | `arcade/tank8.zip` | draws every second picture | 74% | 99% |
| The Crystal of Kings | `arcade/crysking.zip` | draws every second picture | 65% | 100% |
| The Game Paradise - Master of Shooting! | `arcade/gametngk.zip` | draws 1 of 4 pictures | 60% | 96% |
| The Gladiator / Road Of The Sword / Shen Jian (M68k label V101, ARM label V107, ROM 06/06/03 SHEN) | `arcade/theglad.zip` | draws every second picture | 80% | 89% |
| The Killing Blade Plus (China, ver. 300) | `arcade/killbldp.zip` | draws every third picture | 68% | 90% |
| The Outfoxies (World, OU2) | `arcade/outfxies.zip` | draws 2 of 3 pictures | 89% | 97% |
| Thunder Fox (World) | `arcade/thundfox.zip` | draws every second picture | 77% | 97% |
| Thunder Zone (World, rev 1) | `arcade/thndzone.zip` | draws every third picture | 51% | 94% |
| Title Fight (World) | `arcade/titlef.zip` | draws 1 of 3 pictures | 64% | 82% |
| Truxton | `arcade/truxton.zip` | draws every second picture | 75% | 100% |
| Twin Cobra II (Ver 2.1J 1995/11/30) | `arcade/ktiger2.zip` | draws 1 of 3 pictures | 81% | 99% |
| Virtua Bowling (World, V101XCM) | `arcade/vbowl.zip` | draws every second picture | 72% | 98% |
| Wally Wo Sagase! (rev B, Japan, FD1094 317-0197B) | `arcade/wwallyj.zip` | draws every second picture | 61% | 84% |
| World Class Bowling (v1.66) | `arcade/wcbowl.zip` | draws 2 of 3 pictures | 78% | 87% |
| World Pk Soccer V2 (Ver 1.1) | `arcade/wpksocv2.zip` | draws 1 of 3 pictures | 72% | 97% |
| X The Ball | `arcade/xtheball.zip` | draws 2 of 3 pictures | 82% | 73% |
| Xexex (ver EAA) | `arcade/xexex.zip` | draws every second picture | 70% | 99% |
| ZZZ(notgame):Pit Boss II (9221-01C) | `arcade/pitboss2.zip` | draws 2 of 3 pictures | 87% | 94% |
| ZZZ(notgame):Super Pit Boss (9221-02A) | `arcade/spitboss.zip` | draws every second picture | 80% | 100% |
| Zektor (Revision B) | `arcade/zektor.zip` | draws 2 of 3 pictures | 82% | 99% |

The installed files are listed in `/home/pi/.local/share/zanycade/speed-options/receipt.json` on the cabinet. Deleting them undoes the change.

## Hidden from the menu

These 44 games run under half speed even with the best settings found, so they are not in the menu. Nothing was deleted: `.disabled` was added to each file name. To bring one back, remove `.disabled` and restart EmulationStation. The list with checksums is in `/home/pi/.local/share/zanycade/disabled-games/receipt.json` on the cabinet.

| Game | Entry | Emulator | Speed |
|---|---|---|---|
| 1 On 1 Government (Japan) | `arcade/1on1gov.zip` | MAME 2010 | 34% |
| Astra SuperStars (J 980514 V1.002) | `arcade/astrass.zip` | MAME 2003 | black screen |
| Columns '97 (JET 961209 V1.000) | `arcade/colmns97.zip` | MAME 2003 | 6% |
| Cyber Sled (World) | `arcade/cybsled.zip` | MAME 2010 | 28% |
| Five A Side Soccer (ver UAA) | `arcade/fiveside.zip` | MAME 2010 | 22% |
| Flame Gunner | `arcade/flamegun.zip` | MAME 2010 | 42% |
| G-Stream G2020 | `arcade/gstream.zip` | MAME 2010 | 48% |
| G-darius Ver.2 (Ver 2.03J) | `arcade/gdarius2.zip` | MAME 2010 | 28% |
| Gallop Racer 3 (Export) | `arcade/glpracr3.zip` | MAME 2010 | 42% |
| Groove on Fight - Gouketsuji Ichizoku 3 (J 970416 V1.001) | `arcade/groovef.zip` | MAME 2003 | 16% |
| Guardian Force (JUET 980318 V0.105) | `arcade/grdforce.zip` | MAME 2003 | 10% |
| Hard Drivin' (cockpit, rev 7) | `arcade/harddriv.zip` | MAME 2003 | 40% |
| Hard Drivin's Airborne (Prototype) | `arcade/hdrivair.zip` | MAME 2003 | 33% |
| Libero Grande (World, LG2/VER.A) | `arcade/lbgrande.zip` | MAME 2010 | 19% |
| Logic Pro Adventure (Japan) | `arcade/lpadv.zip` | MAME 2010 | 38% |
| Mausuke no Ojama the World (J 960314 V1.000) | `arcade/mausuke.zip` | MAME 2003 | 40% |
| Monster Farm Jump (Japan) | `arcade/mfjump.zip` | MAME 2010 | 27% |
| Oh! Bakyuuun (World, OB2/VER.A) | `arcade/ghlpanic.zip` | MAME 2010 | 27% |
| Pasha Pasha 2 | `arcade/pasha2.zip` | MAME 2010 | 25% |
| Pebble Beach - The Great Shot (JUE 950913 V0.990) | `arcade/pblbeach.zip` | MAME 2003 | 31% |
| Princess Clara Daisakusen (J 960910 V1.000) | `arcade/prikura.zip` | MAME 2003 | 28% |
| Prop Cycle (Rev. PR2 Ver.A, World) | `arcade/propcycl.zip` | MAME 2003 | 37% |
| Puyo Puyo Sun (J 961115 V0.001) | `arcade/puyosun.zip` | MAME 2003 | 43% |
| Raiden Fighters (Germany) | `arcade/rdft.zip` | MAME 2010 | 43% |
| Raiden Fighters 2 - Operation Hell Dive (Germany) | `arcade/rdft2.zip` | MAME 2010 | 47% |
| Raiden Fighters Jet (Germany) | `arcade/rfjet.zip` | MAME 2010 | 46% |
| Ridge Racer (Rev. RR3, World) | `arcade/ridgerac.zip` | MAME 2010 | barely moves |
| Rushing Heroes (ver UAB) | `arcade/rushhero.zip` | MAME 2010 | 39% |
| Senkyu (Japan set 1) | `arcade/senkyu.zip` | MAME 2010 | 41% |
| Skimaxx | `arcade/skimaxx.zip` | MAME 2010 | 37% |
| Soccer Superstars (ver EAC) | `arcade/soccerss.zip` | MAME 2010 | 31% |
| Soukyugurentai / Terra Diver (JUET 960821 V1.000) | `arcade/sokyugrt.zip` | MAME 2003 | 29% |
| Star Gladiator Episode I: Final Crusade (USA 960627) | `arcade/starglad.zip` | MAME 2010 | 44% |
| Steep Slope Sliders (JUET 981110 V1.000) | `arcade/sss.zip` | MAME 2003 | 34% |
| Super World Stadium '98 (Japan, SS81/VER.A) | `arcade/sws98.zip` | MAME 2010 | 36% |
| Super World Stadium '99 (Japan, SS91/VER.A3) | `arcade/sws99.zip` | MAME 2010 | 32% |
| Tank Battle (prototype) | `arcade/tankbatl.zip` | MAME 2015 | 23% |
| Tecmo World Cup Millennium (Japan) | `arcade/tecmowcm.zip` | MAME 2010 | 48% |
| Tenkomori Shooting (World, TKM2/VER.A1) | `arcade/tenkomor.zip` | MAME 2010 | 30% |
| Tetris The Grand Master (Japan 980710) | `arcade/tgmj.zip` | MAME 2010 | 41% |
| The Block Kuzushi (Japan) | `arcade/tblkkuzu.zip` | MAME 2010 | 43% |
| Versus Net Soccer (ver EAD) | `arcade/vsnetscr.zip` | MAME 2010 | 38% |
| Viper Phase 1 (New Version, World) | `arcade/viprp1.zip` | MAME 2010 | 43% |
| Winter Heat (JUET 971012 V1.000) | `arcade/winterht.zip` | MAME 2003 | 14% |

## Still slower than the original

Every installed emulator that knows these games was tried, along with its speed settings. All of these are in the menu.

### Under half speed (4)

| Game | Entry | Emulator | Speed |
|---|---|---|---|
| Mr. Driller (US, DRI3/VER.A2) | `arcade/mrdrillr.zip` | MAME 2003-Plus | 24% |
| Driver's Edge | `arcade/drivedge.zip` | MAME 2010 | 29% |
| Aqua Rush (Japan, AQ1/VER.A1) | `arcade/aquarush.zip` | MAME 2003 | 31% |
| Xevious 3d/g (World, XV32/VER.A) | `arcade/xevi3dg.zip` | MAME 2003 | 34% |

### Half to three-quarters speed (39)

| Game | Entry | Emulator | Speed |
|---|---|---|---|
| Great Sluggers (Japan) | `arcade/gslugrsj.zip` | MAME 2010 | 50% |
| Tondemo Crisis (Japan) | `arcade/tondemo.zip` | MAME 2010 | 52% |
| Up Scope | `arcade/upscope.zip` | MAME 2010 | 52% |
| Dunk Mania (World, DM2/VER.C) | `arcade/dunkmnia.zip` | MAME 2010 | 53% |
| Shienryu (JUET 961226 V1.000) | `arcade/shienryu.zip` | MAME 2003 | 55% |
| Super Football Champ (Ver 2.5O) | `arcade/sfchamp.zip` | MAME 2010 | 55% |
| Gallop Racer (English Ver 10.17.K) | `arcade/glpracr.zip` | MAME 2010 | 57% |
| Prime Goal Ex (Japan, PG1/VER.A) | `arcade/primglex.zip` | MAME 2003-Plus | 57% |
| Galaxy Force 2 | `arcade/gforce2.zip` | FBNeo | 59% |
| International Cup '94 (Ver 2.2O 1994/05/26) | `arcade/intcup94.zip` | MAME 2010 | 59% |
| Sonic Blast Man 2 Special Turbo (SNES bootleg) | `arcade/sblast2b.zip` | MAME 2010 | 60% |
| Star Sweep (World, STP2/VER.A) | `arcade/starswep.zip` | MAME 2003 | 60% |
| Age of Heroes - Silkroad 2 (v0.63 - 2001/02/07) | `arcade/aoh.zip` | MAME 2010 | 62% |
| G-loc Air Battle (World) | `arcade/gloc.zip` | FBNeo | 62% |
| Galactic Storm (Japan) | `arcade/galastrm.zip` | FBNeo | 62% |
| Segasonic The Hedgehog (Japan, rev. C) | `arcade/sonic.zip` | FBNeo | 62% |
| Time Scanner (set 2, System 16B) | `arcade/timescan.zip` | FBNeo | 62% |
| World Class Bowling Deluxe (v2.00) | `arcade/wcbowldx.zip` | MAME 2010 | 62% |
| Command War - Super Special Battle & War Game (Ver 0.0J, prototype) | `arcade/commandw.zip` | MAME 2010 | 63% |
| Recalhorn (Ver 1.42J 1994/5/11, prototype) | `arcade/recalh.zip` | MAME 2010 | 63% |
| Golden Tee 3d Golf (v1.93N) | `arcade/gt3d.zip` | MAME 2010 | 64% |
| Dragon Ball Z V.r.v.s. (Japan) | `arcade/dbzvrvs.zip` | MAME 2010 | 65% |
| Super Monaco Gp (World, Rev B, FD1094 317-0126a) | `arcade/smgp.zip` | FBNeo | 65% |
| Baku Baku Animal (J 950407 V1.000) | `arcade/bakubaku.zip` | MAME 2003 | 66% |
| Sonic Boom (FD1094 317-0053) | `arcade/sonicbom.zip` | FBNeo | 66% |
| The Fallen Angels | `arcade/daraku.zip` | FBNeo | 66% |
| Cyvern - The Dragon Weapons (US) | `arcade/cyvern.zip` | FBNeo | 67% |
| Final Lap R (rev. B) | `arcade/finalapr.zip` | MAME 2010 | 67% |
| Red Baron (Revised Hardware) | `arcade/redbaron.zip` | MAME 2015 | 67% |
| Strike Fighter (World) | `arcade/strkfgtr.zip` | FBNeo | 67% |
| Tetris The Absolute The Grand Master 2 | `arcade/tgm2.zip` | FBNeo | 67% |
| Chase Bombers (World) | `arcade/cbombers.zip` | MAME 2010 | 68% |
| Revolution X (rev 1.0 6/16/94) | `arcade/revx.zip` | MAME 2010 | 69% |
| The Last Starfighter (Prototype) | `arcade/laststar.zip` | MAME 2015 | 70% |
| Freeze (Atari, prototype, English voice, 96/10/25) | `arcade/freezeat.zip` | MAME 2010 | 71% |
| Mr. Dig | `arcade/mrdig.zip` | MAME 2010 | 71% |
| Dark Edge (World) | `arcade/darkedge.zip` | MAME 2010 | 72% |
| X The Ball | `arcade/xtheball.zip` | MAME 2010 | 73% |
| Stadium Cross (World) | `arcade/scross.zip` | MAME 2003 | 74% |

### Three-quarters to 90% (39)

| Game | Entry | Emulator | Speed |
|---|---|---|---|
| Heavyweight Champ | `arcade/hwchamp.zip` | FBNeo | 75% |
| Solvalou (Japan) | `arcade/solvalou.zip` | MAME 2003 | 75% |
| Battle Zone (rev 2) | `arcade/bzone.zip` | MAME 2015 | 76% |
| Hanagumi Taisen Columns - Sakura Wars (J 971007 V1.010) | `arcade/hanagumi.zip` | MAME 2003 | 76% |
| Space Bomber (ver. B) | `arcade/sbomber.zip` | FBNeo | 76% |
| Starblade (World) | `arcade/starblad.zip` | MAME 2003 | 76% |
| Land Maker (Ver 2.01J 1998/06/01) | `arcade/landmakr.zip` | MAME 2010 | 77% |
| Golden Tee '97 (v1.30) | `arcade/gt97.zip` | MAME 2010 | 79% |
| Excite League (FD1094 317-0079) | `arcade/exctleag.zip` | FBNeo | 80% |
| A.B. Cop (World, FD1094 317-0169b) | `arcade/abcop.zip` | FBNeo | 81% |
| Dungeon Magic (Ver 2.2O 1994/04/08) | `arcade/lightbr.zip` | MAME 2010 | 81% |
| S.v.g. - Spectral Vs Generation (M68k label V200, ARM label V200, ROM 10/11/05 S.V.) | `arcade/svg.zip` | FBNeo | 82% |
| Title Fight (World) | `arcade/titlef.zip` | MAME 2003-Plus | 82% |
| Undercover Cops | `arcade/uccopsar.zip` | FBNeo | 82% |
| Asura Blade - Sword Of Dynasty (Japan) | `arcade/asurabld.zip` | FBNeo | 83% |
| Apb - All Points Bulletin (rev 7) | `arcade/apb.zip` | MAME 2010 | 84% |
| Out Run (sitdown/upright, Rev B) | `arcade/outrun.zip` | MAME 2003 | 84% |
| Wally Wo Sagase! (rev B, Japan, FD1094 317-0197B) | `arcade/wwallyj.zip` | FBNeo | 84% |
| Cosmic Cop (World) | `arcade/cosmccop.zip` | FBNeo | 85% |
| Dream Soccer '94 (World, M107 hardware) | `arcade/dsoccr94.zip` | FBNeo | 85% |
| Jurassic Park (World) | `arcade/jpark.zip` | MAME 2003 | 85% |
| Super League (FD1094 317-0045) | `arcade/suprleag.zip` | FBNeo | 85% |
| Lock-on (rev. E) | `arcade/lockon.zip` | MAME 2010 | 86% |
| Robocop 2 (Japan v0.11) | `arcade/robocop2j.zip` | FBNeo | 86% |
| Alien Storm (World, 2 Players, FD1094 317-0154) | `arcade/astorm.zip` | FBNeo | 87% |
| Alien Syndrome (set 4, System 16B, unprotected) | `arcade/aliensyn.zip` | FBNeo | 87% |
| Asura Buster - Eternal Warriors (Japan) | `arcade/asurabus.zip` | FBNeo | 87% |
| Best Bout Boxing | `arcade/bbbxing.zip` | MAME 2003 | 87% |
| Buggy Boy/speed Buggy (cockpit) | `arcade/buggyboy.zip` | MAME 2010 | 87% |
| World Class Bowling (v1.66) | `arcade/wcbowl.zip` | MAME 2003 | 87% |
| After Burner II | `arcade/aburner2.zip` | FBNeo | 88% |
| Cleopatra Fortune (Ver 2.1J 1996/09/05) | `arcade/cleopatr.zip` | MAME 2003 | 88% |
| Darius (World, rev 2) | `arcade/darius.zip` | FBNeo | 88% |
| Evolution Soccer | `arcade/evosocc.zip` | MAME 2010 | 88% |
| Air Assault (World) | `arcade/airass.zip` | FBNeo | 89% |
| Big Fight - Big Trouble In The Atlantic Ocean | `arcade/bigfight.zip` | MAME 2010 | 89% |
| Final Fight 2 (SNES bootleg) | `arcade/ffight2b.zip` | MAME 2010 | 89% |
| Taito Cup Finals (Ver 1.0O 1993/02/28) | `arcade/cupfinal.zip` | MAME 2010 | 89% |
| The Gladiator / Road Of The Sword / Shen Jian (M68k label V101, ARM label V107, ROM 06/06/03 SHEN) | `arcade/theglad.zip` | FBNeo | 89% |
