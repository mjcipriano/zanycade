# Automated hardware-in-the-loop testing

## What exists and was exercised

- Working SSH and existing ROM SMB mount.
- Verified read-only software screenshot of the current EmulationStation display via legacy DispmanX (640×360).
- Release hash checker, four Godot tests, seven LÖVE Wardens tests, and one Pocket Heist logic test all passed locally: **13 checks total**.
- Godot tests used the already installed 3.4.5 headless binary. LÖVE tests used 11.5 in isolated scratch copies; Pocket Heist needed the real audio module with a silent OpenAL backend. Initial harness failures were corrected without changing game source.
- Cobalt Sweep provides raw controller diagnostics and audio tests. Pocket Heist exposes deterministic screenshot scenarios. Godot Wardens has smoke, UI, balance and screenshot test scripts.
- Existing logs: custom setLED.log, home logs/gamerun.log, EmulationStation logs and transient /dev/shm/runcommand.log (absent when inspected). Launch history confirms modern games have previously been played, but logs are not performance measurements.

## Recommended interface

Implement a Python library with a JSON CLI first; add a thin **stdio MCP server** calling the same methods. This supports multiple coding agents without maintaining separate implementations or opening a network port. Keep the controller on the capture/development host; use bounded SSH operations on the Pi. No persistent service is needed for the first milestone.

Every operation returns schema_version, operation/run ID, source commit/artifact hash, timestamps, success/error, evidence paths and explicit unknowns. Use an exclusive cabinet lease across agents and reject state-changing operations without the lease. Separate software-predicted lighting, register readback and camera-observed lighting.

| Operation | Current capability | Next implementation |
|---|---|---|
| list games / status | read-only CLI included | structured snapshot + hashes on demand |
| deploy / restore | design only | staged transaction and verified rollback |
| launch / stop | design only | session-aware supervisor and cleanup |
| press / hold / move | design only | game test adapter first; uinput integration afterward |
| screenshot | DispmanX probe verified | bounded CLI wrapper; record capture metadata |
| video | unavailable for real screen recording here | external UVC + FFmpeg recorder |
| panel image / actual lights | unavailable without camera | ROI calibration and confidence thresholds |
| expected lighting | source model possible | versioned per-game contract, never claim optical state |
| logs / regressions | existing tests run locally | per-run collection and artifact index |

## Input automation

The Pi already exposes /dev/uinput, owned root:input, and pi belongs to input. Input injection is not yet validated. Linux uinput can create a virtual device from userspace ([kernel documentation](https://kernel.org/doc/html/latest/input/uinput.html)). Creating one does not insert events into an existing DragonRise device: it normally adds another controller. Current games often select the first four SDL list entries, so a fifth virtual pad may be ignored. Do not detach physical controllers or assume identical names solve this.

First add an explicit test-only input adapter/diagnostic mode with deterministic seeds, tick-indexed events and an allowlisted local control channel. Then separately verify the Linux/SDL path with virtual devices and explicit test-device selection. Test press/release, holds, diagonals, dead zones, join order, disconnect/reconnect and simultaneous four-player input. A hardware USB-HID emulator is a later option for stronger end-to-end input coverage. A physical button actuator would be required to validate the actual switch and wiring automatically.

## Test layers and evidence

1. Pure logic and fresh-package completeness on the development host.
2. Headless engine smoke tests; local deterministic screenshot tests on a virtual display.
3. Pi smoke/performance tests with the installed runtime and normal launch hooks.
4. HDMI/analog-audio capture for actual output; camera observations for physical lights.
5. Rollback rehearsal, then repeated regressions across builds.

Start with Cobalt Sweep: 1–4 joins, raw button/axis labels, menu actions, reveal/mark/scan/chord, pause diagnostics/audio, and quit. Use stable seeds and assert game state as well as rendered output. For Pocket Heist include collision/doors, enemy line of sight, fixed camera/HUD and upgrades. For Dots Adventure add Level1→2→3→4 progression regression before fixing the duplicated branch. For Wardens test fresh config inclusion, wave/class/tower rules and Pi frame-time limits.

Record frame-time p50/p95/p99, dropped capture frames, CPU/RSS, temperature, throttling flags and audio underruns during reproducible scenarios. Screenshot matching should use masks/tolerance and semantic regions, not exact pixels across different renderers. No Pi frame-rate benchmark or physical test result is claimed yet.

A run should preserve source/build identity, pre/post status, commands, timestamps, input trace, screenshots/video, lighting expectations/observations, logs, metrics and rollback outcome. Kill timed-out test-owned processes only, release inputs in finally blocks and mark partial evidence explicitly.
