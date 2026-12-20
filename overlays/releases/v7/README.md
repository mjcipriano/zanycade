# Collection action guides — v7

Three personal-collection games have sidebar action guides and full cabinet diagrams. **Hotkey + P1 RT** switches between them. Pause separately to read the full guide. The original game area and instruction panels are preserved.

| Game | Cabinet buttons | Active stations |
|---|---|---|
| Aliens | B: Shoot 1 · A: Shoot 2 | P1, P2 |
| Magic Sword | B: Attack · A: Jump; together: magic attack | P1, P2 |
| Double Dragon 3 | B: Punch · A: Jump · Y: Kick | P1, P2 under current default DIP mode |

Double Dragon 3 supports three players, but its current default is two. The full guide dims P3 and explains this setting. No player-count setting was changed. Magic Sword exposes a third generic input in the driver, but its original manual marks the corresponding connector unused.

The Ninja Kids remains pending: its exact driver exposes generic action inputs, and primary action evidence is incomplete. Its default cabinet mode is also two-player despite supporting four.

## Aliens

The guide uses the original Konami labels Shoot 1 and Shoot 2. The left-side instructions remain visible.

![Aliens sidebar and original bezel](aliens-play.png)
![Aliens full cabinet guide](aliens-help.png)

## Magic Sword

Attack and Jump occupy the photographed B and A positions. The full guide includes their combined magic attack.

![Magic Sword sidebar and original bezel](msword-play.png)
![Magic Sword full cabinet guide](msword-help.png)

## Double Dragon 3

The lower-left guide preserves the original move cards on both sides. Punch, Jump and Kick follow the manual's connector order through the installed core's mapping.

![Double Dragon 3 sidebar and original bezel](ddragon3-play.png)
![Double Dragon 3 full cabinet guide](ddragon3-help.png)

## Verification and restoration

Mappings are **source-reviewed**, not cabinet-tested. All three image/preset checks and 11 unit tests passed; each play/help image was visually reviewed. In-game rendering, button actions and toggle behavior still need physical confirmation.

[Interactive previews](index.html) · [Evidence](../../evidence-v7.json) · [Placements](../../placements-v7.json) · [Asset hashes](asset-hashes.json) · [Installation](deployment.json) · [Independent readback](verification.json) · [Rollback receipt](rollback/receipt.json)

Original PNGs and prior override bytes are retained. To restore, use the installer recorded in `build-info.json` with `--restore` and the backup directory in `deployment.json`. Restoration refuses later override drift.

## Rebuilding

Follow the [batch workflow](../../BATCH_WORKFLOW.md), [style](../../STYLE.md) and [authoring rules](../../AGENTS.md). Use the job template with this release's `originals/`, `targets.json`, `../../placements-v7.json`, and a new output directory and release name. Update the copied targets' release name to match. Keep released artifacts immutable.
