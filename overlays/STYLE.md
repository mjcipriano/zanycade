# Overlay style reference

| Element | Convention |
|---|---|
| Canvas | 1920×1080 RGBA; retain the original gameplay transparency |
| Normal state | Original game-specific art plus one P1 sidebar guide |
| Help state | Same bezel plus a top-facing full cabinet diagram |
| Toggle | Hotkey + P1 yellow RT; two states only, wrap back to normal |
| Gameplay | No resize, crop, aspect-ratio change or automatic pause |
| Sidebar background | `#091725`, alpha 0.62, rounded 12-unit corners |
| Border | Pale blue/white, low-opacity outline |
| Typography | DejaVu Sans, white, centered; game actions in two lines where needed |
| Button geometry | P1/P2 curved rows; RT below-left. Full guide from `layout.json` |
| Color source | `hardware/control-trace.json`; color identifies physical position, not action strength |
| Red / blue / green | `#f04558` / `#458dff` / `#41dc9c` |
| Yellow / white-cyan | `#ffd34e` / `#bcf6ff` |
| Button interiors | `#102337`; colored outline, readable action text |
| Inactive players | Keep their physical positions; dim to 0.35 and mark Not used in this game |
| Unused buttons | Label Unused or a dash after mapping review; do not imply unknown means unused |
| Sidebar footer | HOTKEY + RT / CABINET GUIDE |
| Help header | Game title / CABINET CONTROLS; close shortcut and pause reminder |
| Provenance | Evidence in catalog/manifests; never present source review as a physical test |

## Geometry and placement

The sidebar uses a 210×290 local coordinate system, scaled into a reviewed rectangle. The full cabinet uses a 2048×930 diagram derived from the final artwork. Joystick/button centers remain fixed across games. Start controls occupy the rear edge; front/outer coin controls appear separately below the top panel outline.

The sidebar is intentionally small. Keep labels short and concrete: Weak Punch / Medium Punch / Strong Punch, or Attack / Jump. Longer instructions belong in the full guide or documentation. Avoid acronym-only labels that require another lookup. Inspect text at native resolution, not just an enlarged crop.

For every new bezel, record the safe sidebar rectangle and protected instructions in `placements.json` (or a separate file supplied with `--placements`). Existing examples show upper-right sky (Simpsons), upper-right pattern (SF2) and right-side river (Centipede). Do not stretch the actual gameplay window to create space.

## Versioning

Released images are immutable artifacts. Put changes in a new release directory and make new overrides point there. Preserve originals, previous releases and rollback records. Rebuilding with a different Chromium/font version can change antialiasing bytes; keep the validated release PNGs and their hashes even when SVG source is retained.

Optional movement note: `sidebar_note` at local (125,211), 12px, above the shortcut. Use short text such as Joystick: Move. Optional `player_notes` identifies shared controls on a dimmed station; explain alternating play in `guide_note`. Keep the physical button geometry unchanged.

## Compact sidebar for narrow strips

Set `sidebar_style` to `compact` in a placement when the free bezel strip is too narrow for the 210×290 panel. The sidebar then has one row per used button: a small diagram with that button's position filled in, and its action beside it. The default is `panel`. Golden Tee 2K and Tony Hawk's Pro Skater 2 in v8 are the examples.
