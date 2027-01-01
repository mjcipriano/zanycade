# Zanycade

[Control guides for the whole library](overlays/COVERAGE.md) — what each button does, shown on the game's own bezel. [How they were made](overlays/METHOD.md). [Emulator choices changed so games can start](docs/EMULATOR_CHOICES.md). [Game start test results](docs/GAME_START_TESTS.md). [How fast games run](docs/GAME_SPEED.md).

[Per-game button lights](lighting/controller/LAMPS.md) — only the buttons a game uses stay lit.

[Tetris control guides](overlays/TETRIS.md): nine installed guides, with source evidence, inline examples, rebuild instructions and four documented exceptions.

Zanycade is a custom four-player Raspberry Pi arcade cabinet built around RetroPie and EmulationStation. It combines traditional arcade controls, illuminated buttons, a trackball, and custom games made with Godot, LÖVE and MakeCode.

This repository is the cabinet's reference: what is installed, how the controls and lighting work, how games are built and deployed, and how the hardware can be tested. It also provides a home for cabinet photos, wiring diagrams, configuration snapshots and diagnostic tools.

The long-term goal is an agent-assisted development cycle that can build a game, deploy it safely, launch it on the real cabinet, exercise controls, observe the screen and illuminated buttons, collect evidence, and restore the previous build when a test fails.

**Latest verified cabinet baseline: December 13, 2026.** Read-only status, game listing and screen capture are available. Automated deployment, input injection and physical lighting verification are planned capabilities; they have not yet been demonstrated end to end.

## Start here

| If you want to… | Read… |
|---|---|
| Browse the installed game library | [Game inventory](inventory/README.md) · [Searchable page](inventory/games.html) · [CSV](inventory/games.csv) |
| Recover the customized RetroPie setup | [Customizations](docs/RETROPIE_CUSTOMIZATIONS.md) · [Restore procedure](docs/RESTORE.md) · [Recovery artifacts](recovery/README.md) |
| Understand the cabinet and its current state | [Cabinet inventory](docs/CABINET_INVENTORY.md) |
| Continue work as a coding agent | [Agent guide](AGENTS.md), then [Project roadmap](docs/PROJECT_ROADMAP.md) |
| Find a game's source or installed version | [Repository inventory](docs/REPOSITORY_INVENTORY.md) and [Installed games](docs/INSTALLED_GAMES.md) |
| Look up or maintain controls for each game | [Control catalog](controls/README.md) · [Searchable controls](controls/index.html) |
| Build sidebar and full-cabinet screen guides | [Two-state overlays](overlays/README.md) |
| Understand button labels and player order | [Controller mapping](docs/CONTROLLER_MAPPING.md) |
| Inspect the real lighting implementation | [Lighting analysis](docs/LED_CONTROLLER.md) and [Lighting archive](lighting/README.md) |
| Plan a build, deployment or rollback | [Deployment](docs/DEPLOYMENT.md) |
| Add screen capture or a panel camera | [Camera and capture plan](docs/CAMERA_AND_CAPTURE_PLAN.md) |
| Build or repair the control panel | [Construction guide](docs/CABINET_BUILD.md) · [Editable drawings](design/control-panel/README.md) |
| Browse original source material | [Source index](references/README.md) · [Artwork](design/artwork/README.md) |
| Trace controls and wiring | [Photo correlations and candidate LED map](docs/WIRING_TRACE.md) |
| View the cabinet and wiring | [Cabinet photographs](media/README.md) · [Wiring and control diagrams](media/diagrams/README.md) |

## The cabinet

| Component | Current baseline |
|---|---|
| Computer | Raspberry Pi 3 Model B Rev 1.2, ARMv7 |
| Software | Raspbian 10, RetroPie and EmulationStation |
| Display | 1920×1080 at 60 Hz; modern games commonly use a 1280×720 internal canvas |
| Game runtimes | FRT/Godot 3.4 with GLES2; LÖVE 11.1; MakeCode through McAirpos |
| Player controls | Four DragonRise USB controllers, plus a trackball interface |
| Lighting software | PCA9685 over I²C, configured for 16 PWM channels at 60 Hz |
| Audio | Configured analog output, with an existing OpenAL/ALSA setup for LÖVE |

The physical player order, from left to right, is **P3 · P1 · P2 · P4**. Every station has a joystick, B/A/X/Y, Start and Coin/Select. The two center stations also have L/R/RT. Games intended for all four players should support the shared four-button layout.

The panel has 22 gameplay buttons, eight Start/Select controls and four central utility buttons: Exit, Reset, Hotkey and Pause. Electrical input associations and connections between the 16 PWM outputs and physical lamps still require calibration. See [Hardware](docs/HARDWARE.md) and [Controller mapping](docs/CONTROLLER_MAPPING.md).

## Games and source repositories

Game implementation lives in the linked repositories; this repository records its relationship to the cabinet.

| Game or collection | Engine | Source |
|---|---|---|
| Cobalt Sweep | LÖVE | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| Pocket Heist | LÖVE | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| Zany Party (42 mini-games, 1 to 6 players) | LÖVE | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| Zany Sing (karaoke videos and karaoke CDs, phones join in) | LÖVE | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| Zany Jukebox (music library, phones join in) | LÖVE | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| The Battle at Zany Gate (1 to 6 players) | LÖVE | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| Wardens of the Core | Separate Godot and LÖVE versions | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| LOVE Audio Test | LÖVE diagnostic | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| Dots Adventure | Godot | [Platformer](https://github.com/mjcipriano/Platformer) |
| ZanyBattle / PlatformerExtreme | Godot | [ZanyBattle](https://github.com/mjcipriano/ZanyBattle) |
| ZanyBird | Godot | [ZanyBird](https://github.com/mjcipriano/ZanyBird), including its `dev` branch |
| ZanySing | Godot karaoke with trackball navigation | [ZanySing](https://github.com/mjcipriano/ZanySing), including its `dev` branch |
| TestFourPlayer | MakeCode | [makecode-testfourplayer](https://github.com/mjcipriano/makecode-testfourplayer); exact installed build match remains unverified |

Some repositories require access. The separate browser-based pocket-arcade project is outside this cabinet's current development scope. Package hashes, older installed versions, missing provenance and source-versus-release differences are recorded in [Installed games](docs/INSTALLED_GAMES.md).

## Illuminated buttons

The cabinet's actual game lighting controller is `setLedByGame.py`. It chooses channels by ROM path, system or emulator, runs animations on launch, and is called again when a game exits. A separate program provides the startup animation.

The [lighting archive](lighting/README.md) contains the installed scripts, all 17 game/system assignments, startup/launch/exit hooks, historical experiments, driver source, boot configuration, lighting log and SHA-256 manifest. The [game/channel JSON](lighting/game-channel-assignments.json) makes the captured assignments easy to inspect without running the controller.

Known issues include versioned game filenames missing older exact-path mappings and fades that stop above zero duty. Physical channel-to-button assignments and actual lamp color capabilities remain unverified. The archived programs operate hardware when run or imported; consult the [lighting analysis](docs/LED_CONTROLLER.md) before using them.

## The LED panel

![What the panel shows](panel/preview.png)

A Bluetooth panel of 96×16 pixels for the place above the screen. It shows the logo and a clock while the menu waits, the name of a game while it runs, and bosses, points and winners of our own games. Games never wait for it, and it may be switched off and on at any time. See [the LED panel](panel/README.md).

## Development and testing

The [read-only diagnostic CLI](tools/cabinet_readonly.py) supports cabinet status,
installed-game listing and legacy DispmanX screenshots over SSH. The ROM network
share provides access to installed packages.

The package inventory contains 15 top-level custom game packages with SHA-256
hashes. Five modern deployed packages match their repository release files.
The local validation baseline includes thirteen passing release, logic, smoke,
UI and balance checks; physical input behavior, lighting response and gameplay
performance require separate cabinet tests.

The Godot Wardens package is behind its source, and the Wardens LÖVE packaging
instructions omit a required configuration directory. See
[Installed games](docs/INSTALLED_GAMES.md) for build provenance and discrepancies.

The next milestone is a controlled Cobalt Sweep hardware test, followed by button/lighting calibration and a verified deployment/rollback cycle. A screen-capture device and a panel camera will provide independent views of gameplay and physical lighting. See the [Automated testing plan](docs/AUTOMATED_TESTING_PLAN.md), [Camera and capture plan](docs/CAMERA_AND_CAPTURE_PLAN.md) and [Project roadmap](docs/PROJECT_ROADMAP.md).

![Zanycade control panel](media/photos/2026-12-13/392.png)

## Repository layout

```text
AGENTS.md       Guidance for agents continuing cabinet work
docs/           Verified inventories, mappings and development plans
  history/      Original setup instructions retained for reference
lighting/       Installed lighting snapshot, assignments and hashes
panel/          LED panel above the screen: service, driver, animations
design/         Editable panel drawings, revision previews and artwork
references/     Source index, electronics references and historical PDFs
media/          Photos, diagrams and reviewed screenshots
tools/          Read-only cabinet diagnostics
home/           Original repository's historical home-directory files
opt/            Original repository's historical RetroPie configuration
```

The [cabinet photographs](media/README.md) cover the control panel, underside wiring, controller board, USB hub and Raspberry Pi.

## Documentation and history

Runtime inventories, package hashes and configuration snapshots identify the documented cabinet baseline. Game implementation resides in the separate game repositories.

[Historical Godot and RetroPie setup notes](docs/history/GODOT_SETUP_2021.md) contain the original installation commands, configuration examples, export instructions and standalone launch examples. Current runtime and deployment requirements are documented in the inventory and deployment pages.
