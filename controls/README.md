# Per-game control catalog

[Search the controls](index.html) · [JSON catalog](game-controls.json) · [CSV table](game-controls.csv)

The catalog covers all **2,913 inventory file entries** captured December 13, 2026. It includes original arcade input metadata for **2,211 entries**, named button actions for **705**, and configured emulator selections for **2,901**. Inventory entries include dependencies, BIOS files and alternate versions. These counts do not establish playability or unique games.

## Configuration files

| File | Purpose |
|---|---|
| `game-controls.overrides.json` | Editable per-game actions, physical bindings, evidence and eventual LED selections; preserved by refreshes |
| `game-controls.json` | Generated combined catalog; use this for tools and future calibration workflows |
| `game-controls.csv` | Spreadsheet view of reference controls and current verification status |
| `installed-settings.json` | Sanitized selection facts from installed system defaults and ROM overrides, plus the discovered SNES remap file |
| `arcade-reference.json` | Extracted input facts and action labels from pinned upstream sources, with URLs and SHA-256 hashes |

Keys in the override file are **exact inventory-relative ROM paths**, including extension, such as `arcade/1943.zip`. Different versions and systems keep separate records. Titles are display labels, never lookup keys. The override file covers every game that runs in RetroArch and has a driver in its emulator: see [how it was made](../overlays/METHOD.md). None is marked cabinet-tested; physical checks remain pending.

`reference_*` fields describe historical emulator metadata. `actions`, `bindings` and `led_channels` are reserved for reviewed cabinet-specific information. An upstream `BUTTON1` is not automatically panel A, Linux input 0 or PCA9685 channel 0. The configured emulator is the stored selection, not proof of which executable a custom launcher ultimately runs.

## Evidence and limits

The arcade reference is [Libretro MAME2003-plus](https://github.com/libretro/mame2003-plus-libretro), pinned at commit `5c844d2af1915f44ea988efa12ddce434a8a38d6`. Input facts come from `metadata/mame2003-plus.xml`; action labels come from exact same-name functions in `src/controls.c` (numeric ROM names use an `a` prefix). That file credits controls.dat 0.141.1. Only simple `IPT_BUTTONn` return labels are extracted; player-specific expressions and compound controls are not interpreted. No parent/clone action labels are automatically inherited. This is reference evidence, not verification of the installed core's compiled behavior.

The catalog retains the source's player count, which may include alternating players, and button count, which does not describe every steering axis, pedal, service input, start/coin input or button combination. A trackball entry identifies an original control type; it does not establish the cabinet's mouse configuration. Console controller layouts alone cannot establish which buttons a particular console game uses, so console actions require a game-specific review; reviewed examples are in the v5 Tetris release.

Installed runcommand selection resolves legacy hashed ROM overrides first, then normalized system/ROM overrides, then the system default. Emulator command availability is recorded separately. Scripts under Ports and other custom systems can bypass this selection. The SNES `Super Bomber Man 3 (Japan).rmp` file selects device 257 for player 2; its presence does not prove the currently launched game loads that file. It contains no button-action remaps.

## Recording a reviewed mapping

Each `games` override accepts:

| Field | Meaning |
|---|---|
| `actions` | Object mapping a stable action ID to a description, e.g. `{"fire":"Fire"}` |
| `bindings` | Array of `{player, action, panel_button, evidence}`; player 1–4; panel button A/B/X/Y/L/R/RT/Start/Select |
| `led_channels` | `null` means unresolved; an array selects verified channels 0–15; `[]` deliberately means off |
| `verification` | `unverified`, `input_reviewed` (button positions known, some names missing), `source_reviewed`, or `cabinet_tested` |
| `evidence` | Array of references to manuals, source locations or dated cabinet-test records |
| `notes` | Game-specific caveats, combinations, alternate modes or unresolved details |

Set `source_reviewed` after checking game-specific evidence. Set `cabinet_tested` only after testing the selected emulator, inputs and physical controls. LED arrays require that status and evidence; a camera check must identify every lamp affected by a channel, including shared circuits. Start/Coin and utility controls should be recorded separately from gameplay actions where relevant.

Regenerate after edits:

```bash
python3 tools/build_game_controls.py
python3 -m unittest discover -s tools/tests -v
```

Generation reads local JSON only and does not contact or change the Pi. It rejects unknown game keys, malformed bindings and unverified LED selections. It does not deploy these records to the lighting controller. Approved lighting assignments remain in `lighting/controller/led-assignments.json`; promoting a tested mapping there is a separate operation.

## Refreshing evidence

`tools/import_control_evidence.py EVIDENCE_DIRECTORY` imports a private capture containing:

- `live-config.json`: object mapping captured `/opt/retropie/configs/*/emulators.cfg`, remap paths and the installed runcommand script path to their text. Capture without executing configuration or launch scripts.
- `mame2003-plus.xml` and `controls.c`: the pinned upstream files.
- `source.json`: `url` for the XML raw download and its `commit` identifier. Obtain both source files from that same commit.

The importer publishes only selection facts for inventoried games, the reviewed remap contents and extracted upstream facts. Review the generated diff before committing; never publish the entire raw configuration capture. Recheck runcommand's key normalization and precedence if the installed version changes. Then run the builder. Existing overrides survive both import and generation; removed ROM paths cause an explicit error until their overrides are reviewed.

See [physical controller layout](../docs/CONTROLLER_MAPPING.md), [wiring evidence](../docs/WIRING_TRACE.md), and [LED controller](../lighting/controller/README.md).
