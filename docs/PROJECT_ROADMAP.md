# Project roadmap

Baseline: 2026-12-13. Read-only inventory and screen capture are available. Deployment automation, physical input calibration and lighting validation remain planned capabilities.

## Completed

- Verified local host, existing SSH key access and ROM SMB automount.
- Read live lighting script and hooks; backed up custom scripts/configuration with paths and hashes privately.
- Inventoried Pi runtime, controllers, display/audio and installed packages.
- Accessed all six repositories, inspected ZanyBird/ZanySing main/dev and recorded source identities.
- Matched five modern deployed artifacts to repository releases; recovered otherwise untracked love2d-test Lua source.
- Verified Godot source/release drift, Wardens packaging omission and Dots Adventure source progression defect.
- Ran 13 passing local release/logic/smoke/UI/balance checks.
- Captured and inspected the actual current EmulationStation render through a read-only legacy GPU snapshot.
- Established this repository as the cabinet documentation home with a photo index template.
- Confirmed the P1 and P2 lamp channels with a filmed test; only a game's usable buttons light.
- Installed control guides for the whole library: [coverage](../overlays/COVERAGE.md).
- Tested suspect games by starting them in the cabinet's own emulators: [results](GAME_START_TESTS.md).

## Next: controlled first hardware test

1. Measure camera mounting geometry using the cabinet photo reference.
2. Authorize an interactive calibration window: press each control once and confirm its input and current player ordering.
3. Implement the shared Python/JSON CLI with exclusive cabinet lease, bounded launch/stop and rollback. Keep MCP as a thin adapter.
4. Pilot Cobalt Sweep with software screenshots, raw input diagnostics and existing audio test. Verify all four players and reliable return to EmulationStation before automated deployment.
5. Lighting endpoint, fallback, hook quoting and writer-lock fixes are deployed; see `lighting/controller/README.md`. P1 and P2 mappings are complete; the data for P3, P4, Start, Select and the trackball is ready for future hardware.
6. Rebuild stale Godot Wardens with pinned 3.4-compatible tools, compare source/build manifest, stage and hardware-test before replacing anything.
7. Fix and regression-test Dots progression. Preserve the current package for rollback.
8. Purchase and qualify dual video capture after measuring coverage; add analog sound capture if needed.
9. Add cross-game regressions, frame-time baselines, video/panel comparisons and recovery rehearsals.

## Open evidence gaps

- Supply wiring of the always-on lamps (P3, P4, Start, Select, trackball), needed before adding a second lamp controller.
- Physical press calibration and reliable player identity across reboots/device insertion.
- Exact source commits for legacy exported .gdc packages; no decompilation or reproducible historical export comparison yet.
- Archived packages and standalone home-directory DotsAdventure.pck are listed, not exhaustively backed up or compared.
- MakeCode/McAirpos was identified as an additional installed game family; exact ELF/source matches and sources for the other MakeCode games need follow-up.
- Real gameplay capture, Pi load/performance, audio latency, automated lifecycle and input injection remain untested.
- Nearby capture-computer identity, panel dimensions, camera exposure behavior and synchronized capture remain unknown.

Acceptance for the first autonomous loop: a pinned source change passes local tests, produces a complete identified package, backs up and stages safely, launches one game, exercises a known input, captures the actual response, exits cleanly, and restores the previous build on induced failure. A passing desktop test or screenshot alone cannot satisfy that milestone.
