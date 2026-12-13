# Deployment and launch plan

## Current verified mechanisms

EmulationStation launches both Godot and LÖVE through `/opt/retropie/supplementary/runcommand/runcommand.sh 0 _SYS_ <system> <ROM>`. Its custom per-user es_systems.cfg includes LÖVE; reading only the system-wide XML misses that entry.

Godot's configured default is FRT 3.4, passing `--main-pack`, `--audio-driver ALSA`, `--video-driver GLES2` and `--frt exit_on_shiftenter=true`. LÖVE's default is `/usr/bin/love` prefixed with the existing OpenAL configuration and `SDL_JOYSTICK_HIDAPI=0`. Alternative xinit commands exist but are not default.

Start/end hooks manage background music, append gamerun.log, operate physical lighting, and call joystick-selection on start. Thus launching through runcommand is **not** a read-only diagnostic and will operate lights. Launching the binary directly bypasses those behaviors and may compete with EmulationStation for display/input/audio.

The existing ROM SMB automount is functional; SSH/SFTP is preferable for a future verified deployment transaction because exit codes, hashes and rename behavior are easier to audit. Do not assume a bare copy is a complete deployment.

## Proposed deployment transaction

1. Reserve the cabinet with an exclusive lease; verify it is idle and record status.
2. Pin source commit, branch, engine version and build command. Run source tests.
3. Build a fresh artifact in an isolated directory; reject missing required assets/config and archive traversal paths. Record SHA-256 and per-entry hashes.
4. Copy the existing deployed package, runtime config and relevant save data to a timestamped private rollback folder. Verify source/destination hashes. Never copy a live database without its backup API.
5. Upload to a staging filename on the same filesystem; verify hash on the Pi. Rename atomically only after approval for a deployment phase. Keep the previous build and a journal of the transaction.
6. Launch in the correct existing console/session context with captured stdout/stderr and a unique run ID. First establish and test how EmulationStation releases and resumes display ownership; do not assume SSH background execution is sufficient.
7. Exercise input, capture frames/logs, measure performance and confirm exit back to the same EmulationStation session. On failure, restore the prior artifact and verify its hash and launch behavior.
8. Retain evidence, source commit and outcome. Mark a release only after review of hardware results.

Future stop should first request the game's supported quit action, then use a tracked process group with TERM and a timeout if needed. Never use blanket pkill love/godot/emulationstation. The runner must release all synthetic inputs and restore lifecycle hooks on every exit path. FRT Shift+Enter and game-specific Start+Select/Hotkey combos exist, but the automated launch/stop cycle remains unvalidated.

## Builds and compatibility

Godot: use the existing 3.4.5 headless development runtime to check compatibility with FRT 3.4; verify export presets and build fresh ZIP/PCK. LÖVE: ZIP root must contain main.lua/conf.lua with assets/src/config as required. A current desktop LÖVE 11.5 pass does not replace a cabinet 11.1 check. Fix Wardens' missing config directory in packaging instructions before following them. Prefer a single manifest-driven packager and content validation over hand-maintained zip commands.

Do not use `emulationstation --version` as a version probe: it starts another EmulationStation instance on this cabinet.

## Historical launch documentation

The [saved Runcommand reference](../references/software/README.md) explains hook arguments, launch menu behavior and logging. Current cabinet behavior above takes precedence over historical examples. For physical construction, cutting and artwork rather than game packaging, see [CABINET_BUILD.md](CABINET_BUILD.md).
