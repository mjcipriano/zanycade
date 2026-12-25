# Game speed

How fast games run on the cabinet's Raspberry Pi 3, and what was changed to make slow ones faster. Measured December 25, 2026. 100% is the speed of the original machine.

## How speed was measured

- 536 games were timed in their own emulators without using the screen.
- Every game in the two tables below was then launched normally on the cabinet screen, given a coin and Start, and played with random button presses. **Now** is the middle value of those readings. **Before** is usually from the timing without the screen, which can read a little high.
- Speed changes with what is on the screen, so busy scenes can be slower.

## Moved to a faster emulator

| Game | Entry | Before | Now | Speed before | Speed now |
|---|---|---|---|---|---|
| Blade Master (World) | `arcade/bmaster.zip` | `lr-fbneo` | `lr-mame2003` | 84% | 100% |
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

Each game has its own settings file in `/opt/retropie/configs/all/retroarch/config/<emulator>/<game>.opt`; other games are not affected. Drawing every second or third picture makes movement less smooth, but the game itself runs at the right speed.

| Game | Entry | Setting | Speed before | Speed now |
|---|---|---|---|---|
| A.B. Cop (World, FD1094 317-0169b) | `arcade/abcop.zip` | draws every second picture | 69% | 81% |
| After Burner II | `arcade/aburner2.zip` | draws every second picture | 76% | 88% |
| Air Assault (World) | `arcade/airass.zip` | draws every second picture | 77% | 89% |
| Alien Challenge (World) | `arcade/aliencha.zip` | draws every second picture | 75% | 100% |
| Alien Storm (World, 2 Players, FD1094 317-0154) | `arcade/astorm.zip` | draws every second picture | 66% | 87% |
| Alien Syndrome (set 4, System 16B, unprotected) | `arcade/aliensyn.zip` | draws every second picture | 70% | 87% |
| Aqua Jack (World) | `arcade/aquajack.zip` | draws every second picture | 85% | 100% |
| Asteroids Deluxe (rev 3) | `arcade/astdelux.zip` | lines drawn at 640x480; vector antialias disabled; draws every second picture | 32% | 100% |
| Asura Buster - Eternal Warriors (Japan) | `arcade/asurabus.zip` | draws every third picture | 72% | 87% |
| Barrier | `arcade/barrier.zip` | lines drawn at 640x480 | 45% | 100% |
| Best Bout Boxing | `arcade/bbbxing.zip` | draws every second picture | 79% | 98% |
| Black Widow | `arcade/bwidow.zip` | lines drawn at 640x480 | 63% | 100% |
| Bloxeed (Japan, FD1094 317-0139) | `arcade/bloxeed.zip` | draws every third picture | 65% | 100% |
| Bonk's Adventure - Arcade Version | `arcade/bonkadv.zip` | draws every second picture | 89% | 99% |
| Bubble Memories: The Story of Bubble Bobble III (Ver 2.4O 1996/02/15) | `arcade/bubblem.zip` | draws every second picture | 80% | 100% |
| Bullet (FD1094 317-0041) | `arcade/bullet.zip` | draws every second picture | 67% | 98% |
| Cleopatra Fortune (Ver 2.1J 1996/09/05) | `arcade/cleopatr.zip` | draws every second picture | 76% | 85% |
| Cosmic Chasm (set 1) | `arcade/cchasm.zip` | lines drawn at 640x480 | 38% | 100% |
| Cyvern - The Dragon Weapons (US) | `arcade/cyvern.zip` | draws every third picture | 53% | 67% |
| Darius (World, rev 2) | `arcade/darius.zip` | draws every second picture | 72% | 88% |
| DoDonPachi II - Bee Storm (World, ver. 102) | `arcade/ddp2.zip` | draws every second picture | 64% | 94% |
| Dodgem | `arcade/dodgem.zip` | draws every third picture | 73% | 100% |
| Dragon Master | `arcade/drgnmst.zip` | draws every second picture | 87% | 100% |
| DragonBall Z (rev B) | `arcade/dbz.zip` | draws every second picture | 70% | 98% |
| Espgaluda (2003/10/15 Master Ver) | `arcade/espgal.zip` | draws every third picture | 63% | 100% |
| Excite League (FD1094 317-0079) | `arcade/exctleag.zip` | draws every second picture | 50% | 80% |
| Final Lap (Rev E) | `arcade/finallap.zip` | draws every third picture | 31% | 77% |
| Flash Point (set 2, Japan, FD1094 317-0127A) | `arcade/fpoint.zip` | draws every second picture | 67% | 99% |
| Gun & Frontier (World) | `arcade/gunfront.zip` | draws every second picture | 73% | 99% |
| Hammer Away (Japan, prototype) | `arcade/hamaway.zip` | draws every third picture | 67% | 96% |
| Heavyweight Champ | `arcade/hwchamp.zip` | draws every third picture | 53% | 75% |
| Hellfire (2P set) | `arcade/hellfire.zip` | draws every second picture | 88% | 100% |
| Ketsui: Kizuna Jigoku Tachi (2003/01/01. Master Ver.) | `arcade/ket.zip` | draws every third picture | 68% | 100% |
| Knights of Valour 2 (ver. 107, 102, 100HK) | `arcade/kov2.zip` | draws every second picture | 82% | 99% |
| Knights of Valour 2 Plus - Nine Dragons (ver. M205XX, 200, 100CN) | `arcade/kov2p.zip` | draws every second picture | 84% | 100% |
| Knights of Valour Plus (ver. 119, set 1) | `arcade/kovplus.zip` | draws every second picture | 87% | 96% |
| Knights of Valour Super Heroes Plus (ver. 101) | `arcade/kovshp.zip` | draws every second picture | 78% | 97% |
| Major Havoc (rev 3) | `arcade/mhavoc.zip` | lines drawn at 640x480 | 76% | 100% |
| Major League | `arcade/mjleague.zip` | draws every second picture | 81% | 100% |
| Martial Champion (ver EAB) | `arcade/mtlchamp.zip` | draws every third picture | 67% | 100% |
| Martial Masters (ver. 104, 102, 102US) | `arcade/martmast.zip` | draws every second picture | 74% | 90% |
| Marvel Land (US) | `arcade/marvland.zip` | draws every second picture | 82% | 99% |
| Mobile Suit Gundam: EX Revue | `arcade/gundamex.zip` | draws every second picture | 73% | 98% |
| Mutant Fighter (World ver EM-5) | `arcade/mutantf.zip` | draws every second picture | 78% | 99% |
| NBA Jam Tournament Edition (rev 4.0 03/23/94) | `arcade/nbajamte.zip` | draws every second picture | 80% | 100% |
| Night Striker (World) | `arcade/nightstr.zip` | draws every second picture | 72% | 90% |
| Nitro Ball (World, set 1) | `arcade/nitrobal.zip` | draws every second picture | 69% | 100% |
| Omega Race (set 1) | `arcade/omegrace.zip` | lines drawn at 640x480 | 49% | 100% |
| Oriental Legend / Xi You Shi E Zhuan (ver. 126) | `arcade/orlegend.zip` | draws every second picture | 80% | 99% |
| Prop Cycle (Rev. PR2 Ver.A, World) | `arcade/propcycl.zip` | draws every third picture | 23% | 41% |
| Pu·Li·Ru·La (World) | `arcade/pulirula.zip` | draws every second picture | 66% | 100% |
| Quantum (rev 2) | `arcade/quantum.zip` | lines drawn at 640x480; vector antialias disabled | 30% | 100% |
| Rally Bike | `arcade/rallybik.zip` | draws every second picture | 87% | 100% |
| S.v.g. - Spectral Vs Generation (M68k label V200, ARM label V200, ROM 10/11/05 S.V.) | `arcade/svg.zip` | draws every second picture | 66% | 82% |
| Segasonic The Hedgehog (Japan, rev. C) | `arcade/sonic.zip` | draws every third picture | 18% | 62% |
| Solar Quest | `arcade/solarq.zip` | lines drawn at 640x480 | 34% | 100% |
| Space Duel (version 2) | `arcade/spacduel.zip` | lines drawn at 640x480 | 94% | 100% |
| Star Castle (version 3) | `arcade/starcas.zip` | lines drawn at 640x480 | 50% | 100% |
| Starblade (World) | `arcade/starblad.zip` | draws every second picture | 89% | 93% |
| Sundance | `arcade/sundance.zip` | lines drawn at 640x480; vector antialias disabled; draws every second picture | 29% | 100% |
| Super League (FD1094 317-0045) | `arcade/suprleag.zip` | draws every second picture | 52% | 85% |
| Super World Stadium '95 (Japan) | `arcade/sws95.zip` | draws every third picture | 68% | 100% |
| Super World Stadium '97 (Japan) | `arcade/sws97.zip` | draws every third picture | 77% | 100% |
| Suzuka 8 Hours (World, Rev C) | `arcade/suzuka8h.zip` | draws every third picture | 53% | 74% |
| Suzuka 8 Hours 2 (World, Rev B) | `arcade/suzuk8h2.zip` | draws every second picture | 74% | 98% |
| Tailgunner | `arcade/tailg.zip` | lines drawn at 640x480 | 54% | 100% |
| The Gladiator / Road Of The Sword / Shen Jian (M68k label V101, ARM label V107, ROM 06/06/03 SHEN) | `arcade/theglad.zip` | draws every second picture | 80% | 89% |
| The Killing Blade Plus (China, ver. 300) | `arcade/killbldp.zip` | draws every third picture | 68% | 90% |
| Thunder Fox (World) | `arcade/thundfox.zip` | draws every second picture | 77% | 97% |
| Thunder Zone (World, rev 1) | `arcade/thndzone.zip` | draws every third picture | 51% | 94% |
| Truxton | `arcade/truxton.zip` | draws every second picture | 75% | 100% |
| Wally Wo Sagase! (rev B, Japan, FD1094 317-0197B) | `arcade/wwallyj.zip` | draws every second picture | 61% | 84% |
| Xexex (ver EAA) | `arcade/xexex.zip` | draws every second picture | 70% | 99% |
| Zektor (Revision B) | `arcade/zektor.zip` | draws every second picture | 82% | 100% |

The installed files are listed in `/home/pi/.local/share/zanycade/speed-options/receipt.json` on the cabinet. Deleting them undoes the change.

## Still slower than the original

Every installed emulator that knows these games was tried, along with its speed settings. All of them start, and all of them are in the menu.

### Under half speed (52)

| Game | Entry | Emulator | Speed |
|---|---|---|---|
| Ridge Racer (Rev. RR3, World) | `arcade/ridgerac.zip` | MAME 2010 | barely moves |
| Libero Grande (World, LG2/VER.A) | `arcade/lbgrande.zip` | MAME 2010 | 19% |
| Five A Side Soccer (ver UAA) | `arcade/fiveside.zip` | MAME 2010 | 22% |
| tankbatl | `arcade/tankbatl.zip` | MAME 2015 | 23% |
| Pasha Pasha 2 | `arcade/pasha2.zip` | MAME 2010 | 25% |
| 1 On 1 Government (Japan) | `arcade/1on1gov.zip` | MAME 2010 | 27% |
| G-Stream G2020 | `arcade/gstream.zip` | MAME 2010 | 27% |
| Monster Farm Jump (Japan) | `arcade/mfjump.zip` | MAME 2010 | 27% |
| Oh! Bakyuuun (World, OB2/VER.A) | `arcade/ghlpanic.zip` | MAME 2010 | 27% |
| Cyber Sled (World) | `arcade/cybsled.zip` | MAME 2010 | 28% |
| G-darius Ver.2 (Ver 2.03J) | `arcade/gdarius2.zip` | MAME 2010 | 28% |
| Astra SuperStars (J 980514 V1.002) | `arcade/astrass.zip` | MAME 2003 | 30% |
| Mausuke no Ojama the World (J 960314 V1.000) | `arcade/mausuke.zip` | MAME 2003 | 30% |
| Tenkomori Shooting (World, TKM2/VER.A1) | `arcade/tenkomor.zip` | MAME 2010 | 30% |
| The Block Kuzushi (Japan) | `arcade/tblkkuzu.zip` | MAME 2010 | 30% |
| Steep Slope Sliders (JUET 981110 V1.000) | `arcade/sss.zip` | MAME 2003 | 31% |
| Groove on Fight - Gouketsuji Ichizoku 3 (J 970416 V1.001) | `arcade/groovef.zip` | MAME 2003 | 32% |
| Guardian Force (JUET 980318 V0.105) | `arcade/grdforce.zip` | MAME 2003 | 32% |
| Hanagumi Taisen Columns - Sakura Wars (J 971007 V1.010) | `arcade/hanagumi.zip` | MAME 2003 | 32% |
| Puyo Puyo Sun (J 961115 V0.001) | `arcade/puyosun.zip` | MAME 2003 | 32% |
| Skimaxx | `arcade/skimaxx.zip` | MAME 2010 | 32% |
| Super World Stadium '98 (Japan, SS81/VER.A) | `arcade/sws98.zip` | MAME 2010 | 32% |
| Super World Stadium '99 (Japan, SS91/VER.A3) | `arcade/sws99.zip` | MAME 2010 | 32% |
| Baku Baku Animal (J 950407 V1.000) | `arcade/bakubaku.zip` | MAME 2003 | 33% |
| Columns '97 (JET 961209 V1.000) | `arcade/colmns97.zip` | MAME 2003 | 33% |
| Pebble Beach - The Great Shot (JUE 950913 V0.990) | `arcade/pblbeach.zip` | MAME 2003 | 33% |
| Princess Clara Daisakusen (J 960910 V1.000) | `arcade/prikura.zip` | MAME 2003 | 33% |
| Shienryu (JUET 961226 V1.000) | `arcade/shienryu.zip` | MAME 2003 | 33% |
| Soukyugurentai / Terra Diver (JUET 960821 V1.000) | `arcade/sokyugrt.zip` | MAME 2003 | 33% |
| Winter Heat (JUET 971012 V1.000) | `arcade/winterht.zip` | MAME 2003 | 33% |
| Soccer Superstars (ver EAC) | `arcade/soccerss.zip` | MAME 2010 | 34% |
| Dragon Ball Z V.r.v.s. (Japan) | `arcade/dbzvrvs.zip` | MAME 2010 | 35% |
| Dark Edge (World) | `arcade/darkedge.zip` | MAME 2010 | 38% |
| Freeze (Atari, prototype, English voice, 96/10/25) | `arcade/freezeat.zip` | MAME 2010 | 38% |
| Hard Drivin' (cockpit, rev 7) | `arcade/harddriv.zip` | MAME 2003 | 38% |
| Logic Pro Adventure (Japan) | `arcade/lpadv.zip` | MAME 2010 | 38% |
| Versus Net Soccer (ver EAD) | `arcade/vsnetscr.zip` | MAME 2010 | 38% |
| Rushing Heroes (ver UAB) | `arcade/rushhero.zip` | MAME 2010 | 39% |
| Prop Cycle (Rev. PR2 Ver.A, World) | `arcade/propcycl.zip` | MAME 2003 | 41% |
| Raiden Fighters Jet (Germany) | `arcade/rfjet.zip` | MAME 2010 | 41% |
| Senkyu (Japan set 1) | `arcade/senkyu.zip` | MAME 2010 | 41% |
| Tetris The Grand Master (Japan 980710) | `arcade/tgmj.zip` | MAME 2010 | 41% |
| Flame Gunner | `arcade/flamegun.zip` | MAME 2010 | 42% |
| Gallop Racer 3 (Export) | `arcade/glpracr3.zip` | MAME 2010 | 42% |
| Buggy Boy/speed Buggy (cockpit) | `arcade/buggyboy.zip` | MAME 2015 | 43% |
| Raiden Fighters (Germany) | `arcade/rdft.zip` | MAME 2010 | 43% |
| Raiden Fighters 2 - Operation Hell Dive (Germany) | `arcade/rdft2.zip` | MAME 2010 | 43% |
| Viper Phase 1 (New Version, World) | `arcade/viprp1.zip` | MAME 2010 | 43% |
| Hard Drivin's Airborne (Prototype) | `arcade/hdrivair.zip` | MAME 2003 | 44% |
| Star Gladiator Episode I: Final Crusade (USA 960627) | `arcade/starglad.zip` | MAME 2010 | 44% |
| Sonic Blast Man 2 Special Turbo (SNES bootleg) | `arcade/sblast2b.zip` | MAME 2010 | 46% |
| Tecmo World Cup Millennium (Japan) | `arcade/tecmowcm.zip` | MAME 2010 | 48% |

### Half to three-quarters speed (52)

| Game | Entry | Emulator | Speed |
|---|---|---|---|
| Great Sluggers (Japan) | `arcade/gslugrsj.zip` | MAME 2010 | 50% |
| Tondemo Crisis (Japan) | `arcade/tondemo.zip` | MAME 2010 | 52% |
| Up Scope | `arcade/upscope.zip` | MAME 2010 | 52% |
| Cycle Warriors (rev C) | `arcade/cyclwarr.zip` | MAME 2010 | 53% |
| Dunk Mania (World, DM2/VER.C) | `arcade/dunkmnia.zip` | MAME 2010 | 53% |
| Final Fight 2 (SNES bootleg) | `arcade/ffight2b.zip` | MAME 2010 | 54% |
| Stadium Cross (World) | `arcade/scross.zip` | MAME 2003 | 54% |
| Final Lap R (rev. B) | `arcade/finalapr.zip` | MAME 2010 | 55% |
| Super Football Champ (Ver 2.5O) | `arcade/sfchamp.zip` | MAME 2010 | 55% |
| Taito Cup Finals (Ver 1.0O 1993/02/28) | `arcade/cupfinal.zip` | MAME 2010 | 56% |
| Big Fight - Big Trouble In The Atlantic Ocean | `arcade/bigfight.zip` | MAME 2010 | 57% |
| Gallop Racer (English Ver 10.17.K) | `arcade/glpracr.zip` | MAME 2010 | 57% |
| Prime Goal Ex (Japan, PG1/VER.A) | `arcade/primglex.zip` | MAME 2003-Plus | 57% |
| Aqua Rush (Japan, AQ1/VER.A1) | `arcade/aquarush.zip` | MAME 2003 | 58% |
| Dungeon Magic (Ver 2.2O 1994/04/08) | `arcade/lightbr.zip` | MAME 2010 | 58% |
| Galaxy Force 2 | `arcade/gforce2.zip` | FBNeo | 59% |
| International Cup '94 (Ver 2.2O 1994/05/26) | `arcade/intcup94.zip` | MAME 2010 | 59% |
| The Game Paradise - Master of Shooting! | `arcade/gametngk.zip` | MAME 2010 | 60% |
| Xevious 3d/g (World, XV32/VER.A) | `arcade/xevi3dg.zip` | MAME 2003 | 60% |
| Age of Heroes - Silkroad 2 (v0.63 - 2001/02/07) | `arcade/aoh.zip` | MAME 2010 | 62% |
| G-loc Air Battle (World) | `arcade/gloc.zip` | FBNeo | 62% |
| Galactic Storm (Japan) | `arcade/galastrm.zip` | FBNeo | 62% |
| Segasonic The Hedgehog (Japan, rev. C) | `arcade/sonic.zip` | FBNeo | 62% |
| Time Scanner (set 2, System 16B) | `arcade/timescan.zip` | FBNeo | 62% |
| World Class Bowling Deluxe (v2.00) | `arcade/wcbowldx.zip` | MAME 2010 | 62% |
| Command War - Super Special Battle & War Game (Ver 0.0J, prototype) | `arcade/commandw.zip` | MAME 2010 | 63% |
| Mr. Driller (US, DRI3/VER.A2) | `arcade/mrdrillr.zip` | MAME 2003-Plus | 63% |
| Golden Tee 3d Golf (v1.93N) | `arcade/gt3d.zip` | MAME 2010 | 64% |
| Super Invader Attack (bootleg of The Invaders) | `arcade/sia2650.zip` | MAME 2003 | 64% |
| Title Fight (World) | `arcade/titlef.zip` | MAME 2003-Plus | 64% |
| Super Monaco Gp (World, Rev B, FD1094 317-0126a) | `arcade/smgp.zip` | FBNeo | 65% |
| The Crystal of Kings | `arcade/crysking.zip` | MAME 2010 | 65% |
| Sonic Boom (FD1094 317-0053) | `arcade/sonicbom.zip` | FBNeo | 66% |
| The Fallen Angels | `arcade/daraku.zip` | FBNeo | 66% |
| Cyvern - The Dragon Weapons (US) | `arcade/cyvern.zip` | FBNeo | 67% |
| Red Baron (Revised Hardware) | `arcade/redbaron.zip` | MAME 2015 | 67% |
| Strike Fighter (World) | `arcade/strkfgtr.zip` | FBNeo | 67% |
| Tetris The Absolute The Grand Master 2 | `arcade/tgm2.zip` | FBNeo | 67% |
| Chase Bombers (World) | `arcade/cbombers.zip` | MAME 2010 | 68% |
| Fighter's History (World ver 43-09, DE-0395-1 PCB) | `arcade/fghthist.zip` | MAME 2010 | 68% |
| Revolution X (rev 1.0 6/16/94) | `arcade/revx.zip` | MAME 2010 | 69% |
| Final Lap 2 | `arcade/finalap2.zip` | MAME 2010 | 70% |
| The Last Starfighter (Prototype) | `arcade/laststar.zip` | MAME 2015 | 70% |
| Land Maker (Ver 2.01J 1998/06/01) | `arcade/landmakr.zip` | MAME 2010 | 71% |
| Mr. Dig | `arcade/mrdig.zip` | MAME 2010 | 71% |
| Star Sweep (World, STP2/VER.A) | `arcade/starswep.zip` | MAME 2003 | 71% |
| Final Lap 3 (World, set 1) | `arcade/finalap3.zip` | MAME 2010 | 72% |
| Virtua Bowling (World, V101XCM) | `arcade/vbowl.zip` | MAME 2010 | 72% |
| World Pk Soccer V2 (Ver 1.1) | `arcade/wpksocv2.zip` | MAME 2010 | 72% |
| Hoops'96 (Europe/Asia 2.0) | `arcade/hoops96.zip` | MAME 2010 | 74% |
| Suzuka 8 Hours (World, Rev C) | `arcade/suzuka8h.zip` | MAME 2003 | 74% |
| Tank 8 (set 1) | `arcade/tank8.zip` | MAME 2010 | 74% |

### Three-quarters to 90% (45)

| Game | Entry | Emulator | Speed |
|---|---|---|---|
| Arabian Magic (Ver 1.0O 1992/07/06) | `arcade/arabianm.zip` | MAME 2003 | 75% |
| Heavyweight Champ | `arcade/hwchamp.zip` | FBNeo | 75% |
| Battle Zone (rev 2) | `arcade/bzone.zip` | MAME 2015 | 76% |
| Space Bomber (ver. B) | `arcade/sbomber.zip` | FBNeo | 76% |
| Driver's Edge | `arcade/drivedge.zip` | MAME 2010 | 77% |
| Final Lap (Rev E) | `arcade/finallap.zip` | MAME 2003 | 77% |
| Michael Jackson's Moonwalker (World, FD1094/8751 317-0159) | `arcade/mwalk.zip` | MAME 2010 | 77% |
| World Class Bowling (v1.66) | `arcade/wcbowl.zip` | MAME 2003 | 78% |
| Golden Tee '97 (v1.30) | `arcade/gt97.zip` | MAME 2010 | 79% |
| Excite League (FD1094 317-0079) | `arcade/exctleag.zip` | FBNeo | 80% |
| Jurassic Park (World) | `arcade/jpark.zip` | MAME 2003 | 80% |
| ZZZ(notgame):Super Pit Boss (9221-02A) | `arcade/spitboss.zip` | MAME 2010 | 80% |
| A.B. Cop (World, FD1094 317-0169b) | `arcade/abcop.zip` | FBNeo | 81% |
| Twin Cobra II (Ver 2.1J 1995/11/30) | `arcade/ktiger2.zip` | MAME 2003 | 81% |
| Recalhorn (Ver 1.42J 1994/5/11, prototype) | `arcade/recalh.zip` | MAME 2010 | 82% |
| Ring Rage (Ver 2.3O 1992/08/09) | `arcade/ringrage.zip` | MAME 2003 | 82% |
| S.v.g. - Spectral Vs Generation (M68k label V200, ARM label V200, ROM 10/11/05 S.V.) | `arcade/svg.zip` | FBNeo | 82% |
| Undercover Cops | `arcade/uccopsar.zip` | FBNeo | 82% |
| X The Ball | `arcade/xtheball.zip` | MAME 2010 | 82% |
| Asura Blade - Sword Of Dynasty (Japan) | `arcade/asurabld.zip` | FBNeo | 83% |
| Jumping Break | `arcade/jmpbreak.zip` | MAME 2010 | 83% |
| Riding Fight (Ver 1.0O) | `arcade/ridingf.zip` | MAME 2003 | 83% |
| Apb - All Points Bulletin (rev 7) | `arcade/apb.zip` | MAME 2010 | 84% |
| Solvalou (Japan) | `arcade/solvalou.zip` | MAME 2003 | 84% |
| Wally Wo Sagase! (rev B, Japan, FD1094 317-0197B) | `arcade/wwallyj.zip` | FBNeo | 84% |
| Cleopatra Fortune (Ver 2.1J 1996/09/05) | `arcade/cleopatr.zip` | MAME 2003 | 85% |
| Cosmic Cop (World) | `arcade/cosmccop.zip` | FBNeo | 85% |
| Dream Soccer '94 (World, M107 hardware) | `arcade/dsoccr94.zip` | FBNeo | 85% |
| Super League (FD1094 317-0045) | `arcade/suprleag.zip` | FBNeo | 85% |
| Lock-on (rev. E) | `arcade/lockon.zip` | MAME 2010 | 86% |
| Robocop 2 (Japan v0.11) | `arcade/robocop2j.zip` | FBNeo | 86% |
| Alien Storm (World, 2 Players, FD1094 317-0154) | `arcade/astorm.zip` | FBNeo | 87% |
| Alien Syndrome (set 4, System 16B, unprotected) | `arcade/aliensyn.zip` | FBNeo | 87% |
| Asura Buster - Eternal Warriors (Japan) | `arcade/asurabus.zip` | FBNeo | 87% |
| Discs Of Tron (Upright) | `arcade/dotron.zip` | MAME 2010 | 87% |
| Out Run (sitdown/upright, Rev B) | `arcade/outrun.zip` | MAME 2003 | 87% |
| ZZZ(notgame):Pit Boss II (9221-01C) | `arcade/pitboss2.zip` | MAME 2010 | 87% |
| After Burner II | `arcade/aburner2.zip` | FBNeo | 88% |
| Darius (World, rev 2) | `arcade/darius.zip` | FBNeo | 88% |
| Evolution Soccer | `arcade/evosocc.zip` | MAME 2010 | 88% |
| Four Trax | `arcade/fourtrax.zip` | MAME 2003 | 88% |
| Shuffleshot (v1.40) | `arcade/shufshot.zip` | MAME 2003 | 88% |
| Air Assault (World) | `arcade/airass.zip` | FBNeo | 89% |
| The Gladiator / Road Of The Sword / Shen Jian (M68k label V101, ARM label V107, ROM 06/06/03 SHEN) | `arcade/theglad.zip` | FBNeo | 89% |
| The Outfoxies (World, OU2) | `arcade/outfxies.zip` | MAME 2003 | 89% |
