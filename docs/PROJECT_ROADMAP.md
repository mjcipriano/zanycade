# Project roadmap

Discovery baseline: 2026-12-13. No production game/configuration changes, lighting operations, input injection, OS changes, reboots were authorized or performed during discovery. Mike subsequently authorized publishing the lighting material and cabinet documentation on 2026-12-13; the cabinet itself remains unchanged. An unintended separate EmulationStation version probe was stopped; its diagnostic trap is documented.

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

## Next: controlled first hardware test

1. Add approved panel/wiring/controller photos and measure camera mounting geometry. Resolve 16 PWM outputs versus 30 documented buttons.
2. Authorize an interactive calibration window: map one physical input and one lamp channel at a time. Confirm current player ordering and color/brightness behavior.
3. Implement the shared Python/JSON CLI with exclusive cabinet lease, bounded launch/stop and rollback. Keep MCP as a thin adapter.
4. Pilot Cobalt Sweep with software screenshots, raw input diagnostics and existing audio test. Verify all four players and reliable return to EmulationStation before automated deployment.
5. Fix lighting selection/fade endpoints and packaging documentation only in a separately authorized change; test cleanup and failure handling.
6. Rebuild stale Godot Wardens with pinned 3.4-compatible tools, compare source/build manifest, stage and hardware-test before replacing anything.
7. Fix and regression-test Dots progression. Preserve the current package for rollback.
8. Purchase and qualify dual video capture after measuring coverage; add analog sound capture if needed.
9. Add cross-game regressions, frame-time baselines, video/panel comparisons and recovery rehearsals.

## Open evidence gaps

- Exact physical wiring/channel assignments and actual board count/address response.
- Physical press calibration and reliable player identity across reboots/device insertion.
- Exact source commits for legacy exported .gdc packages; no decompilation or reproducible historical export comparison yet.
- Archived packages and standalone home-directory DotsAdventure.pck are listed, not exhaustively backed up or compared.
- MakeCode/McAirpos was identified as an additional installed game family; exact ELF/source matches and sources for the other MakeCode games need follow-up.
- Real gameplay capture, Pi load/performance, audio latency, automated lifecycle and input injection remain untested.
- Nearby capture-computer identity, panel dimensions, camera exposure behavior and synchronized capture remain unknown.

Acceptance for the first autonomous loop: a pinned source change passes local tests, produces a complete identified package, backs up and stages safely, launches one game, exercises a known input, captures the actual response, exits cleanly, and restores the previous build on induced failure. A passing desktop test or screenshot alone cannot satisfy that milestone.
