# Zanycade

Zanycade is a custom four-player Raspberry Pi arcade cabinet built around RetroPie and EmulationStation. It combines traditional arcade controls, illuminated buttons, a trackball, and custom games made with Godot, LÖVE and MakeCode.

This repository is the cabinet's reference: what is installed, how the controls and lighting work, how games are built and deployed, and how the hardware can be tested. It also provides a home for cabinet photos, wiring diagrams, configuration snapshots and diagnostic tools.

The long-term goal is an agent-assisted development cycle that can build a game, deploy it safely, launch it on the real cabinet, exercise controls, observe the screen and illuminated buttons, collect evidence, and restore the previous build when a test fails.

**Latest verified cabinet baseline: December 13, 2026.** Discovery and read-only diagnostics are working. Automated deployment, input injection and physical lighting verification are planned capabilities; they have not yet been demonstrated end to end.

## Start here

| If you want to… | Read… |
|---|---|
| Understand the cabinet and its current state | [Cabinet inventory](docs/CABINET_INVENTORY.md) |
| Continue work as a coding agent | [Agent guide](AGENTS.md), then [Project roadmap](docs/PROJECT_ROADMAP.md) |
| Find a game's source or installed version | [Repository inventory](docs/REPOSITORY_INVENTORY.md) and [Installed games](docs/INSTALLED_GAMES.md) |
| Understand button labels and player order | [Controller mapping](docs/CONTROLLER_MAPPING.md) |
| Inspect the real lighting implementation | [Lighting analysis](docs/LED_CONTROLLER.md) and [Lighting archive](lighting/README.md) |
| Plan a build, deployment or rollback | [Deployment](docs/DEPLOYMENT.md) |
| Add screen capture or a panel camera | [Camera and capture plan](docs/CAMERA_AND_CAPTURE_PLAN.md) |
| Add photos or wiring diagrams | [Media guide](media/README.md) |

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

The documented physical player order, from left to right, is **P3 · P1 · P2 · P4**. Every station has a joystick, B/A/X/Y, Start and Coin/Select. The two center stations also have L/R/RT. Games intended for all four players should support the shared four-button layout.

Runtime details were read from the live cabinet. The physical button layout comes from the existing cabinet specification and still needs a press-by-press calibration. Likewise, 16 configured lighting outputs do not establish how the 30 documented physical buttons are wired. See [Hardware](docs/HARDWARE.md) and [Controller mapping](docs/CONTROLLER_MAPPING.md) for those distinctions.

## Games and source repositories

Game implementation lives in the linked repositories; this repository records its relationship to the cabinet.

| Game or collection | Engine | Source |
|---|---|---|
| Cobalt Sweep | LÖVE | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
| Pocket Heist | LÖVE | [arcade-game-pack](https://github.com/mjcipriano/arcade-game-pack) |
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

## Development and testing

The initial investigation established:

- Working SSH access and the existing ROM network share.
- An inventory of 15 top-level custom game packages with SHA-256 hashes.
- Exact matches between five modern deployed packages and their repository release files.
- Thirteen passing local release, logic, smoke, UI and balance checks.
- A working read-only screenshot of the cabinet's current EmulationStation display.
- A [read-only diagnostic CLI](tools/cabinet_readonly.py) for status, installed-game listing and legacy DispmanX screenshots.

These results establish a starting point. They do not establish physical button behavior, visible LED output, or gameplay performance on the Pi. Godot Wardens also has source changes beyond its packaged release, and the existing Wardens LÖVE packaging instructions omit a required configuration directory. Those findings are documented before further deployment work.

The next milestone is a controlled Cobalt Sweep hardware test, followed by button/lighting calibration and a verified deployment/rollback cycle. A screen-capture device and a panel camera will provide independent views of gameplay and physical lighting. See the [Automated testing plan](docs/AUTOMATED_TESTING_PLAN.md), [Camera and capture plan](docs/CAMERA_AND_CAPTURE_PLAN.md) and [Project roadmap](docs/PROJECT_ROADMAP.md).

![Zanycade control panel](media/photos/2026-12-13/392-masked.png)

## Repository layout

```text
AGENTS.md       Guidance for agents continuing cabinet work
docs/           Verified inventories, mappings and development plans
  history/      Original setup instructions retained for reference
lighting/       Installed lighting snapshot, assignments and hashes
media/          Photos, diagrams and reviewed screenshots
tools/          Read-only cabinet diagnostics
home/           Original repository's historical home-directory files
opt/            Original repository's historical RetroPie configuration
```

The [photo gallery](media/README.md) contains 29 reviewed cabinet photographs, with surrounding room areas masked and original hardware pixels preserved. The photos cover the panel, underside wiring, controller board, USB hub and Pi. A complete electrical wiring/channel map still requires calibration.

## Documentation and history

Record observed behavior separately from assumptions, and keep findings tied to the inspected date, source revision or package hash. Lighting configuration and reviewed lighting history belong here. Credentials, private connection configuration and unrelated private game source do not.

The original README's installation commands, Godot configuration examples, export instructions and standalone launch examples have moved intact to [Historical Godot and RetroPie setup notes](docs/history/GODOT_SETUP_2021.md). Use the current inventory and deployment documentation for ongoing work; the historical page explains how the earlier setup was assembled.
