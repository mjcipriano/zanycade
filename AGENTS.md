# Zanycade agent guide

This repository is the documentation home for the physical four-player Raspberry Pi arcade cabinet, including future photos and wiring records. Start with docs/CABINET_INVENTORY.md and docs/PROJECT_ROADMAP.md. Findings are dated; live evidence outranks old prose.

## Scope and safety

The initial session authorized discovery, local documentation, backups and read-only diagnostics. It did NOT authorize cabinet configuration changes, deployments, input injection, lighting operation, reboots, persistent services or publishing/pushing. Mike subsequently authorized publishing the lighting information to this repository on 2026-12-13; that authorization includes the cabinet documentation and reviewed lighting snapshot. Ask for a new change scope before those actions. Preserve all existing files and uncommitted changes.

The public repository must not contain private access configuration, unreviewed non-lighting logs, credentials, private-game source or unreviewed photos. Keep private backups and machine-specific access notes in a separate private workspace. Lighting scripts, configurations, mappings and reviewed lighting logs are explicitly approved for this public repository; do not classify them as private merely because they contain cabinet paths. Never import/run setLedByGame.py for inspection: top-level code operates lights. PCA9685 construction also resets hardware. Game launch hooks operate lights.

## Access and tools

Use existing SSH authentication and a trusted known-host record; never replace credentials or disable host verification. The cabinet's mDNS name works in the investigated environment, whereas its bare hostname did not. Consult the local private project AGENTS.md for exact access paths and the existing SMB mount. Future agents on the development host can locate that workspace from the host's machine reference. Do not add network addresses or keys here.

`tools/cabinet_readonly.py` offers status, games and legacy DispmanX screenshot operations over SSH. Supply your target and optional known-hosts path explicitly. It has no deployment, launch, stop, input or lighting-write commands. Screenshot files are local private evidence until reviewed. Never use EmulationStation --version on this cabinet: it starts another instance instead of exiting.

## Runtime and controls

Target FRT/Godot 3.4 GLES2 and LÖVE 11.1 on ARMv7. Desktop 3.5/11.5 results are not sufficient. Physical player order is documented P3/P1/P2/P4; logical devices remain P1–P4. Use four shared action buttons, no center-only requirement. See docs/CONTROLLER_MAPPING.md; unknown LED assignments must remain unknown until calibration.

Before changes, record source/artifact hashes and runtime status. After changes, run relevant local tests and approved hardware checks, collect evidence and update documentation. Never claim a deployed build matches source merely because its filename or release hash matches. Keep cabinet metadata here; game implementation stays in its own repository.

## Media

Use media/photos, media/diagrams and media/screenshots for reviewed publication-safe assets. Record date, orientation, labels and provenance in media/README.md. Keep originals private; remove location metadata and sensitive labels before inclusion. Do not invent wiring from photos or guessed channel order.

Photo publication update (2026-12-13): Mike authorized room masking and deterministic Python pixel masks for the supplied cabinet photos. Reviewed copies are published under `media/photos/2026-12-13/`; originals stay private. Retain exact hardware pixels and remove metadata. Do not use generative reconstructions as wiring evidence. This does not authorize live cabinet changes.
