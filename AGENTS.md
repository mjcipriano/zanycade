# Zanycade agent guide

This repository is the documentation home for the physical four-player Raspberry Pi arcade cabinet, including future photos and wiring records. Start with docs/CABINET_INVENTORY.md and docs/PROJECT_ROADMAP.md. Findings are dated; live evidence outranks old prose.

## Scope and safety

Current scope permits read-only diagnostics, local backups and publication of cabinet documentation, lighting references and approved photos. Cabinet configuration changes, game deployments, input injection, lighting operation, reboots and persistent services require explicit authorization. Preserve existing files and uncommitted changes.

The public repository must not contain private access configuration, unreviewed non-lighting logs, credentials, private-game source or unreviewed photos. Keep private backups and machine-specific access notes in a separate private workspace. Lighting scripts, configurations, mappings and reviewed lighting logs are explicitly approved for this public repository; do not classify them as private merely because they contain cabinet paths. Never import/run archived setLedByGame.py or startup demo files for inspection: their top-level code operates lights. The maintained lighting/controller/setLedByGame.py is safe to import and supports hardware-free --dry-run; execution without --dry-run operates lights. PCA9685 construction resets hardware. Game launch hooks operate lights. Maintained source is lighting/controller/, deployed with shared locking on 2026-12-13; preserve historical snapshots.

## Access and tools

Use existing SSH authentication and a trusted known-host record; never replace credentials or disable host verification. The cabinet's mDNS name works in the investigated environment, whereas its bare hostname did not. Consult the local private project AGENTS.md for exact access paths and the existing SMB mount. Future agents on the development host can locate that workspace from the host's machine reference. Do not add network addresses or keys here.

`tools/cabinet_readonly.py` offers status, games and legacy DispmanX screenshot operations over SSH. Supply your target and optional known-hosts path explicitly. It has no deployment, launch, stop, input or lighting-write commands. Screenshot files are local private evidence until reviewed. Never use EmulationStation --version on this cabinet: it starts another instance instead of exiting.

## Runtime and controls

Target FRT/Godot 3.4 GLES2 and LÖVE 11.1 on ARMv7. Desktop 3.5/11.5 results are not sufficient. Physical player order is documented P3/P1/P2/P4; logical devices remain P1–P4. Use four shared action buttons, no center-only requirement. See docs/CONTROLLER_MAPPING.md; unknown LED assignments must remain unknown until calibration.

Before changes, record source/artifact hashes and runtime status. After changes, run relevant local tests and approved hardware checks, collect evidence and update documentation. Never claim a deployed build matches source merely because its filename or release hash matches. Keep cabinet metadata here; game implementation stays in its own repository.

## Media

Use media/photos, media/diagrams and media/screenshots for reviewed publication-safe assets. Record date, orientation, labels and provenance in media/README.md. Keep originals private; remove location metadata and sensitive labels before inclusion. Do not invent wiring from photos or guessed channel order.

## Documentation style

Write static reference documentation about the cabinet: components, configuration, controls, procedures and limitations. Do not include session narration, permission history, photo-processing details or reports of agent activity in user-facing pages. Keep operational work records in the private workspace.

## Design sources

Use docs/CABINET_BUILD.md for physical construction, design/control-panel for editable revisions and references/README.md for provenance and hashes. SVG page dimensions differ from the artwork PDF; neither establishes measured panel dimensions. Preserve source bytes, distinguish hidden/off-page layers from previews, and keep historical prototypes separate from the installed lighting snapshot. P4 has distinct diamond geometry; source shortcut labels can conflict with installed mappings.

## Wiring evidence

See docs/WIRING_TRACE.md and hardware/control-trace.json for passive photo/source correlations. confirmed_led_channel remains null for every control. Candidate arrays are hypotheses, never an executable wiring configuration. L/R candidates are ambiguous pairs; do not collapse them to a single channel. Hardware tests remain separate from passive tracing.

## Per-game control data

`controls/` holds a generated reference catalog and `game-controls.overrides.json` for reviewed edits. `tools/build_game_controls.py` is offline and hardware-free. Never equate upstream BUTTONn with panel labels or LED channels, or inherit clone controls without evidence. Physical button tests remain outstanding; SF2 now has source-reviewed action bindings. The catalog is not deployed lighting configuration.

## Screen overlays

`overlays/` contains the two-state guide layout and reviewed per-bezel placements. `tools/build_overlays.py` and `render_overlays.mjs` build local artifacts; `validate_overlays.py` checks pixel preservation and transparency. Release v1 is installed for Simpsons, SF2 and Centipede; runtime/physical verification is pending. Exact assets and rollback records are under overlays/releases/v1/. Follow overlays/AGENTS.md and STYLE.md for new guides. SF2 action bindings are source-reviewed against the exact installed FB Alpha 2012 revision and live settings; no physical test yet. Centipede remains a physical-label draft; Simpsons has source-reviewed actions in v2. Preserve game-specific art and original core/game overrides; never shrink the viewport as part of this design. Full guide follows top-facing P3/P1/P2/P4 order, not underside references.

Release v2 expands to 35 games (13 four-player, 22 fighters); exact assets, source evidence, targets and rollback records are in overlays/releases/v2 and overlays/evidence-v2.json. All mappings are source-reviewed, not cabinet-tested. Read overlays/AGENTS.md for native MAME input and Mortal Kombat numbering traps.

Release v3 adds eight cooperative arcade guides (six three-player, two two-player). Exact driver input tables and generic B/A/Y RetroPad mapping are recorded in overlays/evidence-v3.json. Avsp and Armwar have different three-button ordering; Final Fight exposes a third Special input in the installed FBNeo driver. Physical verification remains pending.

Release v4 adds ten games from saved favorites/personal collections. overlays/COLLECTIONS.md and collection-priorities.json track 118 references. Joystick-only and upright alternating-player guides use explicit movement/shared-control notes; generic driver button counts require corroboration from game manuals. Physical tests remain pending.

Release v5 adds nine Tetris-family guides across five libretro cores. overlays/TETRIS.md records all 13 inventory entries and four unresolved cases. Console targets use exact content stems, separate from asset slugs. TGM1 MAME 2015 A/B/X differs from TGM2 FBNeo B/A/Y. Original system bezels, backups and source evidence are retained; physical tests pending.

Release v6 adds four personal-collection guides: shinobi, mslugx, scontra and dkongjr. Shinobi input numbering differs across cores; use the hardware-bit correlation recorded in overlays/evidence-v6.json. Upright alternating/shared controls differ from simultaneous two-player guides. Physical checks pending.

Release v7 adds Aliens, Magic Sword and Double Dragon 3. Use overlays/BATCH_WORKFLOW.md and tools/build_overlay_batch.py for concise repeatable batches. Player-count capability is not the active DIP mode; Double Dragon 3 remains two-player. Ninja Kids awaits primary action evidence. Physical tests pending.

Release v8 adds 61 collection games; 99 of 118 saved references now have guides. The other 19 and their reasons are in overlays/COLLECTIONS.md. Read "v8 mapping traps" in overlays/AGENTS.md before mapping MAME 2010 or FBNeo driving games. Physical tests pending.

Releases v9 to v19 cover the whole library from most to least popular: see overlays/COVERAGE.md and overlays/METHOD.md. Button positions come from running each installed core's own input code. Per-game lights use the same data: lighting/controller/LAMPS.md. The P1 and P2 lamp channels were confirmed on video on December 23, 2026. After changing the catalogue, run tools/build_game_controls.py, then tools/build_game_lamps.py. Physical tests pending.

Before changing a game's emulator, compare the installed ROM's checksums with that emulator's own list, including parent and BIOS sets. MAME 2003 and MAME 2010 look only in the game's folder; FBNeo also reads `/home/pi/RetroPie/BIOS`. Changes so far: docs/EMULATOR_CHOICES.md. Ten system archives were added to the arcade ROM folder on December 24, 2026; `neogeo.zip` there must stay a superset of the copy in the BIOS folder, because FBNeo reads it first. Never report a game as broken from file lists: start it with `tools/test_game_start.py` first. All 151 FBNeo games with "missing" files run normally. Results: docs/GAME_START_TESTS.md.

Game speed: results and changes are in docs/GAME_SPEED.md. Measure it on a real launch from RetroArch's own frame counter: `video_driver_frame_count`, an 8-byte integer at address `0x611ed8` in `/proc/<pid>/mem` for the installed 1.8.8 binary (find it again with `nm` after any RetroArch update). Sound-card counters are useless for this, because the sound driver fills gaps with silence. Measure in play, after a coin and Start; title screens read faster. Per-game speed settings are `<game>.opt` files in `configs/all/retroarch/config/<core>/`. Such a file replaces the global core options, so it must hold every line for that core, and RetroArch rewrites it when the game closes. Compare a setting with and without it on real launches: drawing fewer pictures sometimes gains nothing. A game moved into `lr-mame2003` needs its own `DMT-82` line in `videomodes.cfg`, or the saved 1024x768 mode hides its edges.

Launches on the real screen need the owner's agreement. Run the launch script on the cabinet itself (`setsid nohup`), not through a live SSH session. EmulationStation can stay drawn on top of a game started this way, so display snapshots may show the menu; ask RetroArch for a picture instead (`stdin_cmd_enable`, then `SCREENSHOT`). Wake the video screensaver first (player 1 B), because it covers the game. Never cut a launch short or close the SSH session while RetroArch is closing: that locked the graphics chip and needed a restart. In MAME 2003, P1 RT alone opens MAME's own menu, so press Hotkey first and then RT.
