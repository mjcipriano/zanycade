# Favorites and personal collections — v4

Installed December 18, 2026. Ten guides selected from saved favorites and personal collections. Controls follow the exact installed FinalBurn Neo revision and current configuration. Physical tests remain pending.

**Hotkey + P1 yellow RT** switches between the sidebar and full cabinet guide. Pause separately. Gameplay size is unchanged; original artwork and instruction panels are preserved.

[Interactive preview](index.html) · [Collection coverage and queue](../../COLLECTIONS.md) · [Source evidence](../../evidence-v4.json) · [Deployment receipt](deployment.json)

| Game | Collections | P1 controls | Preview |
|---|---|---|---|
| 1941: Counter Attack | zanybots, Zanyworld, michael, favorites | B: Shot; A: Special | [Play](1941-play.png) · [Full guide](1941-help.png) |
| Marvel Super Heroes vs. Street Fighter | zanybots, Zanyworld, michael | Y: Weak Punch; X: Medium Punch; L: Strong Punch; B: Weak Kick; A: Medium Kick; R: Strong Kick; RT: 3x Kick | [Play](mshvsfj-play.png) · [Full guide](mshvsfj-help.png) |
| Street Fighter III: New Generation | zanybots, Zanyworld, michael | Y: Weak Punch; X: Medium Punch; L: Strong Punch; B: Weak Kick; A: Medium Kick; R: Strong Kick; RT: 3x Kick | [Play](sfiii-play.png) · [Full guide](sfiii-help.png) |
| R-Type II | zanybots, Zanyworld, michael | B: Fire; A: Weapon | [Play](rtype2-play.png) · [Full guide](rtype2-help.png) |
| Super Pang | rose, zanybots, Zanyworld | B: Shot | [Play](spang-play.png) · [Full guide](spang-help.png) |
| Frogger | zanybots, violet, Zanyworld | Joystick only | [Play](frogger-play.png) · [Full guide](frogger-help.png) |
| Ms. Pac-Man | rose, zanybots, violet, Zanyworld | Joystick only | [Play](mspacman-play.png) · [Full guide](mspacman-help.png) |
| Pac-Man Plus | rose, zanybots, Zanyworld | Joystick only | [Play](pacplus-play.png) · [Full guide](pacplus-help.png) |
| Jr. Pac-Man | rose, zanybots, Zanyworld | Joystick only | [Play](jrpacman-play.png) · [Full guide](jrpacman-help.png) |
| Galaxian | zanybots, Zanyworld | B: Fire | [Play](galaxian-play.png) · [Full guide](galaxian-help.png) |

## Examples

![1941 action guide](1941-play.png)

1941 retains its original instructions and item panels, with Shot and Special on the cabinet buttons.

![Frogger cabinet guide](frogger-help.png)

Frogger uses the joystick, with no action buttons. In upright mode, alternating turns share P1 controls; P2 Start selects two players. The same shared-control convention applies to the Pac-Man titles, Galaxian and R-Type II in this release.

## Mapping details

R-Type II's Irem manual identifies Fire and Weapon on JAMMA pins 22 and 23; the generic emulator input table exposes two additional buttons that the game does not use. Super Pang's Mitchell manual identifies one Shot button and marks the second button pin unused. These spare driver inputs are not presented as game actions. The manuals and hashes are recorded in the evidence file.

The selected Marvel Super Heroes vs. Street Fighter ROM is the Japanese `mshvsfj` variant, explicitly reviewed against its own driver entry. Street Fighter III is `sfiii` (New Generation), distinct from the previously covered Third Strike. Both keep the installed core's automatic RT three-kick input; hold Hotkey when using RT for the guide.

## Rebuild and restore

Follow [authoring rules](../../AGENTS.md), [style](../../STYLE.md) and [templates](../../templates/). Use a new release name and empty output directory:

```sh
python3 tools/build_game_controls.py
python3 tools/build_overlays.py --source-dir overlays/releases/v4/originals --output-dir /path/to/new-build --placements overlays/placements-v4.json --release-name NEW_VERSION
node tools/render_overlays.mjs /path/to/new-build /path/to/chromium
python3 tools/validate_overlays.py /path/to/new-build
python3 -m unittest discover -s tools/tests -v
```

The new optional `sidebar_note` gives a short movement instruction, while `player_notes` explains shared controls for an otherwise inactive station. A reviewed Start binding identifies an active joystick-only station even when there are no gameplay button bindings. These are explicit reviewed cases; empty unknown bindings must not imply no buttons.

Use the deployment receipt's backup directory with `python3 install_overlay_release.py --restore BACKUP_DIRECTORY` on the cabinet. Restoration refuses subsequent override changes. Original bezel assets and earlier releases remain intact.

Backup: `/home/pi/.local/share/zanycade/overlay-backups/v4-oc0uyht0`. Independent readback verified 30 assets, ten overrides and ten backup snapshots. All ten image validations and nine tests passed; the joystick-only build was checked explicitly and all 41 prior v3 SVG/config outputs reproduced unchanged.
