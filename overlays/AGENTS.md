# Overlay authoring rules

Read `README.md`, `STYLE.md` and `../controls/README.md` before changing overlays.

## Required outcome

The small sidebar must answer **what each button does in this game**. Use actions such as Strong Punch, Jump or Fire, not only A/B/X/Y. Keep the actual P1 button geometry and photographed colors. The full guide shows the physical P3 / P1 / P2 / P4 cabinet layout and the actions for each used station. P3 is staggered; P4 is a diamond. Never substitute the underside drawing's orientation.

## Evidence before labels

1. Match the exact inventory ROM ID and configured core. Read core `retropie.pkg` for revision, and inspect core input code at that revision.
2. Check global, system, actual core and game overrides, the active remap directory, selected controller device and core options. Metadata from a different core is only a lead.
3. Resolve the controller's physical label → RetroPad input → core/game action. Record evidence in `controls/game-controls.overrides.json`; regenerate the catalog. Source review permits a draft with actions; physical checks are required for `cabinet_tested`.
4. Never transfer clone or similarly named game mappings automatically. Never fill an unknown with a plausible guess. The initial Centipede layout-only preset is an unfinished exception, not a template for completed guides.
5. Query the actual core's `retro_get_system_info` library name without initializing or loading content. **FB Alpha 2012 is not FB Alpha.** Using the wrong folder silently misses the per-game override.

## Build workflow

1. Preserve the installed bezel bytes. Copy them into a source directory and record SHA-256.
2. Add a placement based on `templates/placement.example.json`. Inspect the original image. Keep the sidebar outside the transparent game window and preserve existing instruction/score panels. Record protected rectangles. Review each distinct bezel separately.
3. Use the shared renderer and `layout.json`; do not create a different style or rearrange controls per game. Keep game-specific art and full gameplay size.
4. Run the control catalog builder, overlay builder with a new `--release-name`, Chromium renderer and validator. Inspect both images at 1920×1080 and at the physical screen's likely viewing size. Labels must fit inside the circles. Long actions need an intentional short label with an explanation, not clipped text.
5. Use `package_overlay_release.py` with verified deployment targets. Store the completed output under `releases/<version>/`: originals, generated SVG/PNG/CFG, preview, manifests, target metadata and hashes. Do not overwrite an existing release.
6. Test the new files and review the Git diff. Commit/push the authorized cabinet work. Do not publish ROM contents, private access configuration or unrelated raw captures.

## Installation

Use `tools/install_overlay_release.py` on the cabinet: plan-only first, `--apply` only for an authorized installation. It checks core/original/artifact hashes, makes rollback backups, preserves unrelated settings, writes the correct core/game overrides atomically and verifies readback. No global controller edit or viewport change is needed.

Never announce physical success based only on file hashes. After the user launches the game, test sidebar rendering, Hotkey + P1 RT → full guide → sidebar, correct actions, pause/start/coin and existing hotkeys. The guide does not pause the game. Record physical confirmation separately from installation.

Keep originals and prior releases. Preserve a deployment receipt and backup bytes. For rollback use `--restore BACKUP_DIRECTORY`; it refuses if overrides have changed since deployment. Review drift instead of forcing restoration. Removing a newly created override during rollback is intentional and must be within the authorized rollback request.

## Mapping traps established by v2

Read native MAME saved input configuration as well as RetroArch remaps. A saved entry can match its stored default; file presence alone does not imply remapping. Resolve button numbering through the installed core's RetroPad table.

Mortal Kombat's historical controls.c labels disagree with the installed MAME 2003 driver input ordering. Match hardware port bits to named inputs in the pinned MAME driver evidence, then map installed button numbers through the installed core. Do not copy controls.dat labels by number. MAME 2010 and MAME 2003 also differ in RetroPad order. Preserve P1 RT's MAME-menu function and FBNeo's automatic three-kick mapping in action labels.

Optional `guide_note` text belongs beneath the help subtitle; use it for combinations/context while keeping the sidebar short. See evidence-v2.json and controls/game-controls.overrides.json for exact per-title references.

## Collection priorities and joystick-only games

Use COLLECTIONS.md and collection-priorities.json to prioritize saved favorites and personal collections; refresh the live memberships before relying on the snapshot. Favorite flags can exist while the Favorites menu is disabled. Preserve stale references and identify them rather than deleting them. Non-RetroArch custom launchers need their own display solution.

A verified Start binding keeps a joystick-only station active in the renderer. Do not give unknown empty bindings this meaning. `sidebar_note` can identify movement; `player_notes` overrides the dimmed station message for shared-control games. Check cabinet DIP mode: two supported players may alternate on P1 controls in upright mode; cocktail inputs are not simultaneous stations. Generic shared driver tables can expose unused buttons/players; corroborate with the exact game's manual (R-Type II and Super Pang examples in evidence-v4.json).

## Console paths and Tetris mapping traps

Release v5 demonstrates `override_name` for exact console content stems (spaces and region tags included), distinct from the asset slug, and `original_relative_path` for the active system bezel. Both are validated by the installer. Preserve the actual inherited artwork instead of choosing an unused matching game PNG. Extend existing targets rather than changing their default interpretation.

TGM1 on installed MAME 2015 uses A/B/X; TGM2 on FBNeo uses B/A/Y. Check every special input-mapping branch before applying a generic table. Generic three-button tables do not establish actions for Final Tetris or Puzzle King's subgames. Do not attach RetroArch overlays to standalone Mupen64Plus. See TETRIS.md for all pending entries and preserve Super Tetris 3's extensive override.

## Shinobi and Neo Geo numbering

Shinobi's installed FBNeo System16afire3 table orders bits 0/1/2 as Fire 1/2/3, while MAME SYS16_JOY1 calls the same bits BUTTON3/1/2. The reviewed actions are cabinet B Magic, A Attack, Y Jump. Match port bits before borrowing action labels. Metal Slug X uses generic B/A/Y only without the Neo Geo modern-device override; its fourth emulated button is unused according to the SNK manual. See evidence-v6.json.

## Efficient batches and player-count defaults

Use [BATCH_WORKFLOW.md](BATCH_WORKFLOW.md) and `tools/build_overlay_batch.py` for subsequent sets. One limited-context research subagent may handle exact input tables/manuals; keep deployment with the parent. Reuse revision-pinned source and capture settings once per batch. Print concise summaries, retain full logs on disk.

v7 confirms Aliens Shoot 1/Shoot 2 (not Jump), Magic Sword's unused third generic input, and Double Dragon 3's Punch/Jump/Kick ordering. Double Dragon 3 and Ninja Kids default to two players despite supporting three/four. Check actual DIP options before enabling additional stations. Ninja Kids action evidence remains pending.

## v8 mapping traps

- MAME 2010 writes saved sequence types in the order standard, decrement, increment, while its enum is standard, increment, decrement. A saved `type="decrement"` is therefore the pedal **press** key. Spy Hunter: B is Gas; A is only the Weapons Van.
- FBNeo has per-game branches in `retro_input.cpp`. Chase H.Q. and Hang-On do not follow the generic table; read the branch first.
- MAME 2003 Warlords defaults to cocktail mode, so four stations are active.
- A game with no Start input in its driver needs a `guide_note`, not an invented Start action.
- In MAME 2003 games P1 RT is also MAME's menu button. RetroArch blocks it only after Hotkey has been held briefly, so pressing both together opens the guide and MAME's menu. Hold Hotkey, then press RT.
- An action on RetroPad button 4 (Hotkey) can be intercepted by RetroArch. Say so in `guide_note`; do not remap.
- Two actions can share one button in saved settings (Final Lap 3 Gas and Shift). Label both.
- Some override files do not exist yet (Elevator Action, Pole Position II). The installer creates them and its restore removes them.
- Generic two-button drivers stay pending unless a source ties an action to the exact input bit or button number.

## Library-wide releases (v9 and later)

Read [METHOD.md](METHOD.md) first. Rules learned while covering the whole library:

- **Never copy a button number between emulators.** Match the hardware bit. MAME 0.78 and 0.139 number some games differently, FBNeo has its own order, and controls.dat usually follows the older order where they differ.
- MAME 2010 has special layouts for several fighting games (`SF_LAYOUT`, `MK_LAYOUT`, `TEKKEN_LAYOUT` in `retromain.c`). FBNeo has per-game branches in `retro_input.cpp`, for example Alien vs. Predator.
- In MAME 2010's default layout, player 2 has no buttons 5 and 6.
- Every Taito F3 game shares one input table with a dial and up to six buttons. It does not say what a game uses. The same is true for Neo Geo, ST-V and other shared tables.
- Driver player counts include cocktail inputs. Use the nplayers list with the current DIP switches.
- A game can lack a Start input, or have a control that this panel does not reach. The guide says so.
- Do not fetch from launchbox-app.com: its robots.txt refuses Anthropic agents. Some v11 to v17 evidence cites its images; they were read before this was noticed, and no copies are kept.
- One browser message is limited to 4 MB. `render_overlays.mjs` reads large pictures in parts.

Full-size images are not stored in this repository from v9 on. Keep it that way: the library would add several gigabytes.
