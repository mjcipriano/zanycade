# Cooperative arcade guides — v3

Installed December 18, 2026. Eight cooperative beat ’em ups, with game-specific action labels and a full cabinet guide. Six support three players; Final Fight and The Punisher support two. Unused player stations are dimmed. Physical button and in-game rendering tests remain pending.

**Hotkey + P1 yellow RT** switches between the P1 sidebar and full guide. Pause separately. Gameplay size is unchanged; original artwork and instruction panels are preserved.

[Interactive preview](index.html) · [Evidence](../../evidence-v3.json) · [Placements](../../placements-v3.json) · [Installation receipt](deployment.json)

| Game | Players | Physical buttons | Previews |
|---|---|---|---|
| Alien vs. Predator | 3 | B: Shot; A: Attack; Y: Jump | [Play](avsp-play.png) · [Cabinet](avsp-help.png) |
| Armored Warriors | 3 | B: Attack; A: Jump; Y: Shot | [Play](armwar-play.png) · [Cabinet](armwar-help.png) |
| Cadillacs and Dinosaurs | 3 | B: Attack; A: Jump | [Play](dino-play.png) · [Cabinet](dino-help.png) |
| Final Fight | 2 | B: Attack; A: Jump; Y: Special | [Play](ffight-play.png) · [Cabinet](ffight-help.png) |
| Knights of the Round | 3 | B: Attack; A: Jump | [Play](knights-play.png) · [Cabinet](knights-help.png) |
| The King of Dragons | 3 | B: Attack; A: Jump | [Play](kod-play.png) · [Cabinet](kod-help.png) |
| The Punisher | 2 | B: Attack; A: Jump | [Play](punisher-play.png) · [Cabinet](punisher-help.png) |
| Warriors of Fate | 3 | B: Attack; A: Jump | [Play](wof-play.png) · [Cabinet](wof-help.png) |

## Examples

![Alien vs. Predator with P1 action guide](avsp-play.png)

Alien vs. Predator retains the original instruction panels and adds Shot, Attack and Jump in cabinet positions.

![Three-player cabinet guide for Alien vs. Predator](avsp-help.png)

The full guide shows P3 / P1 / P2 active and dims P4.

## Mapping notes

Alien vs. Predator uses B for Shot, A for Attack and Y for Jump. Armored Warriors uses B for Attack, A for Jump and Y for Shot. These are the physical cabinet letters, not the letters printed on the original arcade artwork.

The installed FinalBurn Neo driver exposes Final Fight's third input as Special, mapped to Y. This core-specific input still needs physical confirmation. The other FinalBurn Neo titles in this release use B for Attack and A for Jump. Directional attacks and combinations remain contextual.

All mappings are source-reviewed against the exact selected core revisions and live configuration. No LED assignments are inferred. Prior releases remain unchanged.

## Rebuild and restore

Use the shared [authoring rules](../../AGENTS.md), [style](../../STYLE.md), and [templates](../../templates/). From the repository root:

```sh
python3 tools/build_game_controls.py
python3 tools/build_overlays.py --source-dir overlays/releases/v3/originals --output-dir /path/to/new-build --placements overlays/placements-v3.json --release-name NEW_VERSION
node tools/render_overlays.mjs /path/to/new-build /path/to/chromium
python3 tools/validate_overlays.py /path/to/new-build
python3 -m unittest discover -s tools/tests -v
```

Recheck the installed core identities, selections and settings before packaging a new release. Retain generated PNGs and hashes; a different renderer/font version may change antialiasing. Never overwrite an existing release.

The deployment receipt records the cabinet backup directory. On the cabinet, run `python3 install_overlay_release.py --restore BACKUP_DIRECTORY` using the repository installer. Restoration checks for subsequent changes before restoring saved overrides or removing only newly created ones. Original bezel files remain untouched.

Backup directory: `/home/pi/.local/share/zanycade/overlay-backups/v3-173b9ry2`. Independent readback verified 24 installed assets, eight overrides and eight backups. Eight image validations and nine tests passed.
