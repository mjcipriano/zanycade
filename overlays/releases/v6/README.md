# Collection action guides — v6

Installed December 20, 2026. Four guides from the personal collections use source-reviewed controls for the installed FinalBurn Neo revision. Physical button and in-game display tests remain pending.

**Hotkey + P1 yellow RT** switches between the sidebar and full cabinet guide. Pause separately. Gameplay dimensions and original artwork remain intact.

[Interactive preview](index.html) · [Source evidence](../../evidence-v6.json) · [Collection coverage](../../COLLECTIONS.md) · [Deployment receipt](deployment.json)

| Game | Cabinet action buttons | Players |
|---|---|---|
| Shinobi | B: Ninja Magic; A: Attack; Y: Jump | Alternating turns on P1; P2 Start selects two players |
| Metal Slug X | B: Shoot; A: Jump; Y: Grenade | P1/P2 simultaneous |
| Super Contra | B: Shoot; A: Jump | P1/P2 simultaneous |
| Donkey Kong Jr. | B: Jump | Alternating turns on P1; P2 Start selects two players |

## Shinobi

![Shinobi sidebar](shinobi-play.png)

The guide sits below the upper face artwork, with the bottom logos preserved. The installed FBNeo driver exposes input bits 0/1/2 as Fire 1/2/3. These correspond to Ninja Magic/Attack/Jump, producing **B = Ninja Magic, A = Attack, Y = Jump**. The same hardware bits have different button numbers in MAME; copying its numbered labels directly would be incorrect. Sega's manual and the pinned MAME input definitions provide the action cross-reference.

![Shinobi cabinet guide](shinobi-help.png)

The full guide identifies shared P1 controls for alternating turns in upright mode.

## Metal Slug X

![Metal Slug X sidebar](mslugx-play.png)

The left sidebar preserves the title and right-side artwork. The original SNK manual identifies Neo Geo A/B/C as Shoot/Jump/Grenade and D as unused. The installed generic RetroPad mapping puts these actions on cabinet B/A/Y. Grenade operates the cannon while riding a vehicle. The guide covers both active stations.

## Super Contra

![Super Contra sidebar](scontra-play.png)

Shoot and Jump follow Konami's wiring table and the installed driver's input bits. The lower-right guide leaves the title, Konami logo and character faces unobscured. Both central stations are active.

## Donkey Kong Jr.

![Donkey Kong Jr. sidebar](dkongjr-play.png)

Jump is the sole action button. The guide is below the existing right-hand instructions; the original Nintendo instruction card at left remains intact. Upright alternating turns share P1 controls.

## Rebuild and restore

Use the shared [authoring rules](../../AGENTS.md), [style reference](../../STYLE.md) and [templates](../../templates/). From the repository root:

```sh
python3 tools/build_game_controls.py
python3 tools/build_overlays.py --source-dir overlays/releases/v6/originals --output-dir /path/to/empty-build --placements overlays/placements-v6.json --release-name NEW_VERSION
node tools/render_overlays.mjs /path/to/empty-build /path/to/chromium
python3 tools/validate_overlays.py /path/to/empty-build
python3 -m unittest discover -s tools/tests -v
```

Review and update the release target metadata before packaging with `tools/package_overlay_release.py`. Recheck the live core, applicable options and remaps before installation. The installer plans changes unless `--apply` is supplied.

Rollback backup: `/home/pi/.local/share/zanycade/overlay-backups/v6-2nycmy42`. Use the cabinet installer recorded in [build-info.json](build-info.json) with `--restore` and this directory. Later override drift is refused. The original settings and receipt are retained in [rollback](rollback/).

Four image/preset checks and ten unit tests passed. Independent readback verified 12 deployed assets, four overrides and four backup snapshots. All play/help images were reviewed. EmulationStation remained running. These checks do not replace gameplay or physical-button testing.
